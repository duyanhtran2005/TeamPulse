param(
    [switch]$SeedDemo,
    [switch]$Test
)
$ErrorActionPreference = 'Stop'
$OutputEncoding = [Text.UTF8Encoding]::new($false)
if (!(Get-Command docker -ErrorAction SilentlyContinue)) {
    throw 'Install Docker Desktop, reopen this window and run START_DATABASE.cmd again.'
}

function Test-DockerEngine {
    try {
        $null = docker info --format '{{.ServerVersion}}' 2>$null
        return $LASTEXITCODE -eq 0
    } catch { return $false }
}

if (!(Test-DockerEngine)) {
    $candidates = @(
        (Join-Path $env:LOCALAPPDATA 'Programs/DockerDesktop/Docker Desktop.exe'),
        (Join-Path $env:ProgramFiles 'Docker/Docker/Docker Desktop.exe')
    )
    $desktop = $candidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
    if (!$desktop) { throw 'Docker engine is unavailable. Open Docker Desktop and enable Linux containers.' }
    Start-Process -FilePath $desktop -WindowStyle Hidden
    Write-Output 'Waiting for Docker Desktop to start...'
    $deadline = [DateTime]::UtcNow.AddMinutes(3)
    while (!(Test-DockerEngine)) {
        if ([DateTime]::UtcNow -gt $deadline) { throw 'Docker Desktop did not become ready. Check its WSL/virtualization status.' }
        Start-Sleep -Seconds 3
    }
}
$environmentFile = Join-Path $PSScriptRoot '.env'
if (!(Test-Path -LiteralPath $environmentFile)) {
    $bytes = New-Object byte[] 24
    $generator = [Security.Cryptography.RandomNumberGenerator]::Create()
    $generator.GetBytes($bytes)
    $generator.Dispose()
    $password = [BitConverter]::ToString($bytes).Replace('-', '').ToLowerInvariant()
    $content = "POSTGRES_PORT=5433`nPOSTGRES_PASSWORD=$password`nDATABASE_URL=postgresql://teampulse:${password}@localhost:5433/teampulse`n"
    [IO.File]::WriteAllText($environmentFile, $content)
}
docker compose --project-directory $PSScriptRoot --env-file $environmentFile config --quiet
if ($LASTEXITCODE -ne 0) { throw 'Invalid Docker Compose configuration.' }
docker compose --project-directory $PSScriptRoot --env-file $environmentFile up -d --wait --wait-timeout 120
if ($LASTEXITCODE -ne 0) { throw 'PostgreSQL could not start. Check Docker Desktop.' }
'SELECT 1 AS connection_ok;' |
    docker compose --project-directory $PSScriptRoot --env-file $environmentFile exec -T db sh -c 'export PGPASSWORD="$POSTGRES_PASSWORD"; exec psql -h 127.0.0.1 -U teampulse -d teampulse -v ON_ERROR_STOP=1'
if ($LASTEXITCODE -ne 0) { throw 'Password authentication failed. Restore the .env matching this existing database volume.' }
foreach ($migration in (Get-ChildItem (Join-Path $PSScriptRoot 'migrations') -Filter '*.sql' | Sort-Object Name)) {
    Get-Content -Raw -Encoding UTF8 $migration.FullName |
        docker compose --project-directory $PSScriptRoot --env-file $environmentFile exec -T db psql -U teampulse -d teampulse -v ON_ERROR_STOP=1
    if ($LASTEXITCODE -ne 0) { throw "Migration failed: $($migration.Name)" }
}
foreach ($script in @(
    @{Enabled=$SeedDemo; Path='seed_demo.sql'},
    @{Enabled=$Test; Path='tests/workflows.sql'}
)) {
    if ($script.Enabled) {
        Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot $script.Path) |
            docker compose --project-directory $PSScriptRoot --env-file $environmentFile exec -T db psql -U teampulse -d teampulse -v ON_ERROR_STOP=1
        if ($LASTEXITCODE -ne 0) { throw "SQL script failed: $($script.Path)" }
    }
}
docker compose --project-directory $PSScriptRoot --env-file $environmentFile exec -T db psql -U teampulse -d teampulse -v ON_ERROR_STOP=1 -c 'SELECT version FROM public.teampulse_migrations ORDER BY version;'
if ($LASTEXITCODE -ne 0) { throw 'Database connection verification failed.' }
$portLine = Get-Content $environmentFile | Where-Object { $_ -match '^POSTGRES_PORT=' } | Select-Object -First 1
$port = ($portLine -split '=', 2)[1]
Write-Output "TeamPulse database is ready on localhost:$port. Connection configuration is in database/.env."
