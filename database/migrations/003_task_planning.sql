BEGIN;
SELECT pg_advisory_xact_lock(71020261212);

ALTER TABLE teampulse.tasks
    ADD COLUMN IF NOT EXISTS parent_id uuid,
    ADD COLUMN IF NOT EXISTS depends_on uuid;
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM public.teampulse_migrations WHERE version=3) THEN
        ALTER TABLE teampulse.tasks
            ADD FOREIGN KEY (group_id,parent_id) REFERENCES teampulse.tasks(group_id,id),
            ADD FOREIGN KEY (group_id,depends_on) REFERENCES teampulse.tasks(group_id,id);
    END IF;
END;
$$;
CREATE INDEX IF NOT EXISTS task_children ON teampulse.tasks(parent_id);
CREATE INDEX IF NOT EXISTS task_dependents ON teampulse.tasks(depends_on);

-- task_guard already locks the group before writes. Check the resulting edges
-- AFTER the statement so a multi-row insert cannot hide a circular wait.
CREATE OR REPLACE FUNCTION teampulse.guard_task_plan() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    IF TG_OP='UPDATE' AND (NEW.parent_id,NEW.depends_on) IS DISTINCT FROM (OLD.parent_id,OLD.depends_on) THEN
        IF OLD.status IN ('in_review','confirmed','cancelled') OR btrim(NEW.change_reason)=''
           OR NEW.changed_by <> (SELECT leader_id FROM teampulse.groups WHERE id=NEW.group_id) THEN
            RAISE EXCEPTION 'Changing task links requires the leader, an editable task and a reason';
        END IF;
    END IF;
    IF NEW.status IN ('in_review','confirmed','cancelled') AND EXISTS (
        SELECT FROM teampulse.tasks WHERE parent_id=NEW.id AND status NOT IN ('confirmed','cancelled')
    ) THEN RAISE EXCEPTION 'Unfinished child tasks'; END IF;
    IF NEW.status NOT IN ('confirmed','cancelled') AND EXISTS (
        SELECT FROM teampulse.tasks WHERE id=NEW.parent_id AND status IN ('in_review','confirmed','cancelled')
    ) THEN RAISE EXCEPTION 'Parent task is locked'; END IF;
    IF NEW.status='cancelled' AND EXISTS (
        SELECT FROM teampulse.tasks WHERE depends_on=NEW.id AND status NOT IN ('confirmed','cancelled')
    ) THEN RAISE EXCEPTION 'Active dependent tasks'; END IF;
    IF NEW.status NOT IN ('confirmed','cancelled') AND EXISTS (
        SELECT FROM teampulse.tasks WHERE id=NEW.depends_on AND
            (status='cancelled' OR (NEW.status='in_review' AND status<>'confirmed'))
    ) THEN RAISE EXCEPTION 'Prerequisite is unavailable or unfinished'; END IF;

    IF TG_OP='INSERT' OR (NEW.parent_id,NEW.depends_on) IS DISTINCT FROM (OLD.parent_id,OLD.depends_on) THEN
        IF EXISTS (
            WITH RECURSIVE edges(src,dst) AS (
                SELECT parent_id,id FROM teampulse.tasks WHERE group_id=NEW.group_id AND parent_id IS NOT NULL
                UNION ALL
                SELECT id,depends_on FROM teampulse.tasks WHERE group_id=NEW.group_id AND depends_on IS NOT NULL
            ), reachable(id) AS (
                SELECT dst FROM edges WHERE src=NEW.id
                UNION
                SELECT e.dst FROM edges e JOIN reachable r ON e.src=r.id
            )
            SELECT FROM reachable WHERE id=NEW.id
        ) THEN RAISE EXCEPTION 'Circular task dependency'; END IF;
    END IF;
    RETURN NEW;
END;
$$;
DROP TRIGGER IF EXISTS task_plan_guard ON teampulse.tasks;
CREATE TRIGGER task_plan_guard AFTER INSERT OR UPDATE ON teampulse.tasks
    FOR EACH ROW EXECUTE FUNCTION teampulse.guard_task_plan();

CREATE OR REPLACE VIEW teampulse.pending_reviews AS
SELECT t.group_id,t.id AS task_id,t.reviewer_id,s.created_at AS submitted_at,
       now() - s.created_at >= interval '48 hours' AS warning
FROM teampulse.tasks t JOIN teampulse.submissions s ON s.task_id=t.id AND s.task_version=t.version
WHERE t.status='in_review';
INSERT INTO public.teampulse_migrations(version) VALUES (3) ON CONFLICT DO NOTHING;
COMMIT;
