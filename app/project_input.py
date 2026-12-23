import re
from pathlib import PurePosixPath

PROJECT_TYPES = {".txt", ".md", ".rst", ".adoc", ".csv", ".pdf", ".docx", ".py", ".js", ".jsx", ".ts", ".tsx",
                 ".html", ".css", ".java", ".kt", ".go", ".rs", ".c", ".cpp", ".h", ".cs",
                 ".php", ".rb", ".sql", ".json", ".yaml", ".yml", ".toml", ".xml", ".vue", ".svelte"}
IGNORED_DIRS = {".git", ".svn", ".hg", "node_modules", "vendor", ".venv", "venv",
                "__pycache__", "dist", "build", "target", "coverage", ".next", ".nuxt",
                ".cache", "bin", "obj", "secrets", "credentials", "data", "output"}
IGNORED_NAMES = {"package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml",
                 "composer.lock", "cargo.lock", "poetry.lock", "uv.lock", ".ds_store", "thumbs.db"}
PROJECT_MAX_CANDIDATES = 160
PROJECT_MAX_FILE = 128 * 1024
PROJECT_MAX_UPLOAD = 3 * 1024 * 1024
PROJECT_MAX_DOCS = 24
PROJECT_CONTEXT_BYTES = 96 * 1024


def project_policy():
    return {
        "extensions": sorted(PROJECT_TYPES), "ignore_dirs": sorted(IGNORED_DIRS),
        "ignore_names": sorted(IGNORED_NAMES), "max_files": PROJECT_MAX_CANDIDATES,
        "max_file_bytes": PROJECT_MAX_FILE, "max_upload_bytes": PROJECT_MAX_UPLOAD,
        "max_candidates": PROJECT_MAX_CANDIDATES,
    }


SENSITIVE_NAME = re.compile(
    r"^\.(?:env|npmrc|pypirc|netrc)|(?:^|[._-])(?:secrets?|credentials?|service[-_]?account|"
    r"private[-_]?key|api[-_]?keys?|tokens?)(?:[._-]|$)|^id_(?:rsa|ed25519|ecdsa)(?:\.|$)"
    r"|\.(?:pem|key|p12|pfx|jks|keystore)$", re.IGNORECASE)


def project_path(raw):
    if not isinstance(raw, str) or not 1 <= len(raw) <= 480 or "\\" in raw or ":" in raw:
        raise ValueError
    if any(ord(char) < 32 for char in raw):
        raise ValueError
    parts = raw.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise ValueError
    return PurePosixPath(raw)


def path_exclusion(path):
    if any(SENSITIVE_NAME.search(part) for part in path.parts):
        return "sensitive_name"
    if (path.name.lower() in IGNORED_NAMES or any(
        part.lower() in IGNORED_DIRS or part.startswith(".") for part in path.parts
    ) or path.name.lower().endswith((".min.js", ".min.css", ".bundle.js"))):
        return "ignored"
    if path.suffix.lower() not in PROJECT_TYPES:
        return "unsupported"
    return None


def priority(path):
    name = path.name.lower()
    if re.search(r"readme|requirements?|spec|de[-_ ]?bai|yeu[-_ ]?cau|ban[-_ ]?giao|roadmap|plan", name):
        rank = 0
    elif path.suffix.lower() in {".md", ".txt", ".rst", ".adoc"}:
        rank = 1
    elif name in {"package.json", "pyproject.toml", "pom.xml", "go.mod", "docker-compose.yml"}:
        rank = 2
    else:
        rank = 3
    return rank, len(path.parts), str(path).casefold()


CREDENTIAL = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bsk-(?:or-v1-|proj-|ant-)?[a-z0-9_-]{20,}\b"
    r"|\b(?:gh[pousr]_[a-z0-9]{20,}|github_pat_[a-z0-9_]{20,}|(?:AKIA|ASIA)[A-Z0-9]{16}"
    r"|AIza[\w-]{35}|xox[baprs]-[\w-]{12,})\b"
    r"|\beyJ[\w-]{8,}\.eyJ[\w-]{8,}\.[\w-]{12,}"
    r"|\b(?:[\w-]*(?:api[_-]?key|secret|token|pass(?:word|wd)?|access[_-]?key))"
    r"""['"]?\s*[:=]\s*(?:['"][^'"\r\n]{4,}['"]|[\w@.!+$/=-]{8,})"""
    r"|\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqps?)://[^\s:/]+:[^\s@]+@"
    r"|\bbearer\s+[\w.-]{18,}",
    re.IGNORECASE,
)


def contains_credential(text, configured_secrets=()):
    return bool(CREDENTIAL.search(text) or any(
        len(secret) >= 8 and secret in text for secret in configured_secrets
    ))
