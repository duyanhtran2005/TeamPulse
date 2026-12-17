BEGIN;
SELECT pg_advisory_xact_lock(71020261212);
CREATE TABLE IF NOT EXISTS public.teampulse_migrations (
    version integer PRIMARY KEY,
    applied_at timestamptz NOT NULL DEFAULT now()
);

-- The entire migration is atomic and safe to run again.
DO $migration$
BEGIN
IF EXISTS (SELECT 1 FROM public.teampulse_migrations WHERE version = 1) THEN
    RETURN;
END IF;

CREATE SCHEMA teampulse;
CREATE TABLE teampulse.users (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    email text NOT NULL CHECK (email = lower(btrim(email)) AND position('@' IN email) > 1),
    display_name text NOT NULL CHECK (btrim(display_name) <> ''),
    auth_subject text UNIQUE,
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (email)
);

CREATE TABLE teampulse.groups (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    name text NOT NULL CHECK (btrim(name) <> ''),
    course text,
    description text,
    deadline timestamptz,
    timezone text NOT NULL DEFAULT 'Asia/Bangkok',
    created_by uuid NOT NULL REFERENCES teampulse.users(id),
    leader_id uuid NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE teampulse.members (
    group_id uuid NOT NULL REFERENCES teampulse.groups(id),
    user_id uuid NOT NULL REFERENCES teampulse.users(id),
    joined_at timestamptz NOT NULL DEFAULT now(),
    exited_at timestamptz,
    exit_kind text CHECK (exit_kind IN ('left', 'removed')),
    PRIMARY KEY (group_id, user_id),
    CHECK ((exited_at IS NULL) = (exit_kind IS NULL))
);
ALTER TABLE teampulse.groups ADD CONSTRAINT leader_membership
    FOREIGN KEY (id, leader_id) REFERENCES teampulse.members(group_id, user_id)
    DEFERRABLE INITIALLY DEFERRED;

CREATE TABLE teampulse.tasks (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL REFERENCES teampulse.groups(id),
    title text NOT NULL CHECK (btrim(title) <> ''),
    description text NOT NULL DEFAULT '',
    scope_note text NOT NULL DEFAULT '',
    assignee_id uuid NOT NULL,
    reviewer_id uuid NOT NULL,
    due_at timestamptz,
    status text NOT NULL DEFAULT 'todo'
        CHECK (status IN ('todo','in_progress','blocked','in_review','changes_requested','confirmed','cancelled')),
    version integer NOT NULL DEFAULT 1 CHECK (version > 0),
    changed_by uuid NOT NULL,
    change_reason text NOT NULL DEFAULT '',
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (group_id, id),
    FOREIGN KEY (group_id, assignee_id) REFERENCES teampulse.members(group_id, user_id),
    FOREIGN KEY (group_id, reviewer_id) REFERENCES teampulse.members(group_id, user_id),
    FOREIGN KEY (group_id, changed_by) REFERENCES teampulse.members(group_id, user_id)
);

-- Paths identify server-managed uploads. File bytes live in upload storage.
CREATE TABLE teampulse.files (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL REFERENCES teampulse.groups(id),
    uploaded_by uuid NOT NULL,
    original_name text NOT NULL CHECK (btrim(original_name) <> ''),
    relative_path text NOT NULL CHECK (relative_path !~ '(^/|(^|/)\.\.(/|$)|\\)'),
    storage_key text NOT NULL UNIQUE CHECK (btrim(storage_key) <> ''),
    media_type text NOT NULL,
    byte_size bigint NOT NULL CHECK (byte_size >= 0),
    sha256 text CHECK (sha256 ~ '^[0-9a-f]{64}$'),
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (group_id, id),
    FOREIGN KEY (group_id, uploaded_by) REFERENCES teampulse.members(group_id, user_id)
);
CREATE TABLE teampulse.evidence (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL REFERENCES teampulse.groups(id),
    task_id uuid,
    submitted_by uuid NOT NULL,
    description text NOT NULL DEFAULT '',
    file_id uuid,
    url text CHECK (url ~ '^https?://[^[:space:]]+$'),
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (group_id, id),
    CHECK (file_id IS NOT NULL OR url IS NOT NULL OR btrim(description) <> ''),
    FOREIGN KEY (group_id, task_id) REFERENCES teampulse.tasks(group_id, id),
    FOREIGN KEY (group_id, file_id) REFERENCES teampulse.files(group_id, id),
    FOREIGN KEY (group_id, submitted_by) REFERENCES teampulse.members(group_id, user_id)
);
CREATE TABLE teampulse.feedback (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL REFERENCES teampulse.groups(id),
    task_id uuid,
    author_id uuid NOT NULL,
    body text NOT NULL CHECK (btrim(body) <> ''),
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (group_id, id),
    FOREIGN KEY (group_id, task_id) REFERENCES teampulse.tasks(group_id, id),
    FOREIGN KEY (group_id, author_id) REFERENCES teampulse.members(group_id, user_id)
);
CREATE TABLE teampulse.feedback_attachments (
    group_id uuid NOT NULL,
    feedback_id uuid NOT NULL,
    evidence_id uuid NOT NULL,
    PRIMARY KEY (feedback_id, evidence_id),
    FOREIGN KEY (group_id, feedback_id) REFERENCES teampulse.feedback(group_id, id),
    FOREIGN KEY (group_id, evidence_id) REFERENCES teampulse.evidence(group_id, id)
);
CREATE TABLE teampulse.submissions (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL,
    task_id uuid NOT NULL,
    submitted_by uuid NOT NULL,
    task_version integer NOT NULL,
    note text NOT NULL DEFAULT '',
    evidence_snapshot jsonb NOT NULL DEFAULT '[]',
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE (group_id, id),
    UNIQUE (task_id, task_version),
    FOREIGN KEY (group_id, task_id) REFERENCES teampulse.tasks(group_id, id),
    FOREIGN KEY (group_id, submitted_by) REFERENCES teampulse.members(group_id, user_id)
);
CREATE TABLE teampulse.submission_evidence (
    group_id uuid NOT NULL,
    submission_id uuid NOT NULL,
    evidence_id uuid NOT NULL,
    PRIMARY KEY (submission_id, evidence_id),
    FOREIGN KEY (group_id, submission_id) REFERENCES teampulse.submissions(group_id, id),
    FOREIGN KEY (group_id, evidence_id) REFERENCES teampulse.evidence(group_id, id)
);
CREATE TABLE teampulse.reviews (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    submission_id uuid NOT NULL UNIQUE REFERENCES teampulse.submissions(id),
    reviewer_id uuid NOT NULL REFERENCES teampulse.users(id),
    decision text NOT NULL CHECK (decision IN ('accepted', 'changes_requested')),
    reason text NOT NULL DEFAULT '',
    created_at timestamptz NOT NULL DEFAULT now(),
    CHECK (decision <> 'changes_requested' OR btrim(reason) <> '')
);
CREATE TABLE teampulse.task_history (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    task_id uuid NOT NULL REFERENCES teampulse.tasks(id),
    actor_id uuid NOT NULL REFERENCES teampulse.users(id),
    old_data jsonb,
    new_data jsonb NOT NULL,
    reason text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE teampulse.reminder_rules (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL,
    task_id uuid NOT NULL,
    recipient_id uuid NOT NULL,
    minutes_before integer NOT NULL CHECK (minutes_before >= 0),
    channel text NOT NULL DEFAULT 'in_app' CHECK (channel IN ('in_app','email')),
    enabled boolean NOT NULL DEFAULT true,
    UNIQUE (task_id, recipient_id, minutes_before, channel),
    FOREIGN KEY (group_id, task_id) REFERENCES teampulse.tasks(group_id, id),
    FOREIGN KEY (group_id, recipient_id) REFERENCES teampulse.members(group_id, user_id)
);
CREATE TABLE teampulse.notification_outbox (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL,
    recipient_id uuid NOT NULL,
    task_id uuid,
    dedup_key text NOT NULL UNIQUE,
    channel text NOT NULL CHECK (channel IN ('in_app','email')),
    payload jsonb NOT NULL DEFAULT '{}',
    scheduled_at timestamptz NOT NULL DEFAULT now(),
    status text NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','processing','sent','failed','cancelled')),
    attempts integer NOT NULL DEFAULT 0 CHECK (attempts >= 0),
    locked_until timestamptz,
    sent_at timestamptz,
    last_error text,
    FOREIGN KEY (group_id, recipient_id) REFERENCES teampulse.members(group_id, user_id),
    FOREIGN KEY (group_id, task_id) REFERENCES teampulse.tasks(group_id, id)
);
CREATE TABLE teampulse.ai_jobs (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id uuid NOT NULL,
    requested_by uuid NOT NULL,
    task_id uuid,
    purpose text NOT NULL CHECK (purpose IN ('suggest_tasks','check_work')),
    consented_at timestamptz NOT NULL,
    status text NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','processing','succeeded','failed','cancelled')),
    provider text,
    model text,
    request_key text NOT NULL UNIQUE,
    result jsonb,
    last_error text,
    created_at timestamptz NOT NULL DEFAULT now(),
    FOREIGN KEY (group_id, requested_by) REFERENCES teampulse.members(group_id, user_id),
    FOREIGN KEY (group_id, task_id) REFERENCES teampulse.tasks(group_id, id),
    UNIQUE (group_id, id),
    CHECK (purpose <> 'check_work' OR task_id IS NOT NULL)
);
CREATE TABLE teampulse.ai_job_files (
    group_id uuid NOT NULL,
    job_id uuid NOT NULL,
    file_id uuid NOT NULL,
    PRIMARY KEY (job_id, file_id),
    FOREIGN KEY (group_id, job_id) REFERENCES teampulse.ai_jobs(group_id, id),
    FOREIGN KEY (group_id, file_id) REFERENCES teampulse.files(group_id, id)
);

CREATE INDEX members_by_user ON teampulse.members(user_id) WHERE exited_at IS NULL;
CREATE INDEX tasks_by_assignee ON teampulse.tasks(group_id, assignee_id, status);
CREATE INDEX tasks_by_due_date ON teampulse.tasks(due_at) WHERE status NOT IN ('confirmed','cancelled');
CREATE INDEX evidence_by_task ON teampulse.evidence(task_id, created_at);
CREATE INDEX feedback_by_group ON teampulse.feedback(group_id, created_at);
CREATE INDEX submissions_by_task ON teampulse.submissions(task_id, created_at DESC);
CREATE INDEX history_by_task ON teampulse.task_history(task_id, created_at);
CREATE INDEX notifications_pending ON teampulse.notification_outbox(scheduled_at) WHERE status IN ('pending','processing');
CREATE INDEX ai_jobs_pending ON teampulse.ai_jobs(created_at) WHERE status = 'pending';

INSERT INTO public.teampulse_migrations(version) VALUES (1);
END;
$migration$;
COMMIT;
