BEGIN;
SELECT pg_advisory_xact_lock(71020261212);

CREATE OR REPLACE FUNCTION teampulse.create_leader_membership() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    IF NEW.leader_id <> NEW.created_by THEN
        RAISE EXCEPTION 'The group creator must be the initial leader';
    END IF;
    INSERT INTO teampulse.members(group_id, user_id) VALUES (NEW.id, NEW.created_by);
    RETURN NEW;
END;
$$;
DROP TRIGGER IF EXISTS group_creator_is_leader ON teampulse.groups;
CREATE TRIGGER group_creator_is_leader AFTER INSERT ON teampulse.groups
    FOR EACH ROW EXECUTE FUNCTION teampulse.create_leader_membership();

CREATE OR REPLACE FUNCTION teampulse.guard_member_exit() RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    leader uuid;
BEGIN
    SELECT leader_id INTO leader FROM teampulse.groups WHERE id = OLD.group_id FOR UPDATE;
    IF NEW.group_id <> OLD.group_id OR NEW.user_id <> OLD.user_id THEN
        RAISE EXCEPTION 'Membership identity cannot change';
    END IF;
    IF NEW.exited_at IS NOT NULL THEN
        IF OLD.user_id = leader THEN
            RAISE EXCEPTION 'Transfer leadership before leaving the group';
        END IF;
        IF EXISTS (SELECT 1 FROM teampulse.tasks WHERE group_id = OLD.group_id
            AND status NOT IN ('confirmed','cancelled')
            AND (assignee_id = OLD.user_id OR reviewer_id = OLD.user_id)) THEN
            RAISE EXCEPTION 'Reassign open tasks and reviews before removing this member';
        END IF;
    END IF;
    RETURN NEW;
END;
$$;
DROP TRIGGER IF EXISTS member_exit_guard ON teampulse.members;
CREATE TRIGGER member_exit_guard BEFORE UPDATE ON teampulse.members
    FOR EACH ROW EXECUTE FUNCTION teampulse.guard_member_exit();

CREATE OR REPLACE FUNCTION teampulse.guard_leader_change() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM teampulse.members WHERE group_id = NEW.id
        AND user_id = NEW.leader_id AND exited_at IS NULL) THEN
        RAISE EXCEPTION 'The leader must be an active member';
    END IF;
    RETURN NEW;
END;
$$;
DROP TRIGGER IF EXISTS leader_change_guard ON teampulse.groups;
CREATE TRIGGER leader_change_guard BEFORE UPDATE OF leader_id ON teampulse.groups
    FOR EACH ROW EXECUTE FUNCTION teampulse.guard_leader_change();

CREATE OR REPLACE FUNCTION teampulse.guard_task() RETURNS trigger
LANGUAGE plpgsql AS $$
DECLARE
    leader uuid;
    member_count integer;
BEGIN
    SELECT leader_id INTO leader FROM teampulse.groups WHERE id = NEW.group_id FOR UPDATE;
    IF TG_OP = 'UPDATE' AND (NEW.id <> OLD.id OR NEW.group_id <> OLD.group_id) THEN
        RAISE EXCEPTION 'Task identity cannot change';
    END IF;
    IF NOT EXISTS (SELECT 1 FROM teampulse.members WHERE group_id = NEW.group_id
        AND user_id = NEW.changed_by AND exited_at IS NULL) THEN
        RAISE EXCEPTION 'Task actor must be an active member';
    END IF;
    IF TG_OP = 'INSERT' OR NEW.status NOT IN ('confirmed','cancelled') THEN
        IF (SELECT count(*) FROM teampulse.members WHERE group_id = NEW.group_id
            AND exited_at IS NULL AND user_id IN (NEW.assignee_id, NEW.reviewer_id))
            <> (CASE WHEN NEW.assignee_id = NEW.reviewer_id THEN 1 ELSE 2 END) THEN
            RAISE EXCEPTION 'Assignee and reviewer must be active members';
        END IF;
    END IF;
    SELECT count(*) INTO member_count FROM teampulse.members
        WHERE group_id = NEW.group_id AND exited_at IS NULL;
    IF NEW.assignee_id = NEW.reviewer_id AND member_count > 1 THEN
        RAISE EXCEPTION 'Choose another member to review this task';
    END IF;
    IF TG_OP = 'INSERT' THEN
        IF NEW.changed_by <> leader OR NEW.status <> 'todo' THEN
            RAISE EXCEPTION 'The leader creates tasks with todo status';
        END IF;
        NEW.version := 1;
    ELSE
        IF NEW.version <> OLD.version THEN
            RAISE EXCEPTION 'Use the current version in the UPDATE WHERE clause';
        END IF;
        IF NEW.status IS DISTINCT FROM OLD.status AND NOT (
            (OLD.status = 'todo' AND NEW.status IN ('in_progress','cancelled')) OR
            (OLD.status = 'in_progress' AND NEW.status IN ('in_review','blocked','cancelled')) OR
            (OLD.status = 'blocked' AND NEW.status IN ('in_progress','cancelled')) OR
            (OLD.status = 'in_review' AND NEW.status IN ('confirmed','changes_requested','in_progress')) OR
            (OLD.status IN ('changes_requested','confirmed') AND NEW.status = 'in_progress')
        ) THEN
            RAISE EXCEPTION 'Invalid task status transition';
        END IF;
        IF ROW(NEW.title,NEW.description,NEW.scope_note,NEW.assignee_id,NEW.reviewer_id,NEW.due_at)
            IS DISTINCT FROM ROW(OLD.title,OLD.description,OLD.scope_note,OLD.assignee_id,OLD.reviewer_id,OLD.due_at) THEN
            IF NEW.changed_by <> leader OR btrim(NEW.change_reason) = '' OR OLD.status IN ('in_review','confirmed') THEN
                RAISE EXCEPTION 'Plan changes require the leader, a reason and no pending review';
            END IF;
        END IF;
        IF NEW.status IS DISTINCT FROM OLD.status THEN
            IF NEW.status IN ('confirmed','changes_requested') THEN
                IF NEW.changed_by <> OLD.reviewer_id OR NOT EXISTS (
                    SELECT 1 FROM teampulse.submissions s JOIN teampulse.reviews r ON r.submission_id = s.id
                    WHERE s.task_id = OLD.id AND s.task_version = OLD.version
                    AND r.reviewer_id = NEW.changed_by
                    AND r.decision = CASE NEW.status WHEN 'confirmed' THEN 'accepted' ELSE 'changes_requested' END
                ) THEN RAISE EXCEPTION 'A matching review is required'; END IF;
            ELSIF NEW.changed_by NOT IN (leader, OLD.assignee_id) THEN
                RAISE EXCEPTION 'Only the leader or assignee can update this status';
            END IF;
            IF NEW.status = 'in_review' AND NOT EXISTS (
                SELECT 1 FROM teampulse.submissions WHERE task_id = OLD.id
                    AND task_version = OLD.version + 1 AND submitted_by = OLD.assignee_id
            ) THEN RAISE EXCEPTION 'Submit the task before requesting review'; END IF;
            IF (NEW.status IN ('blocked','cancelled') OR OLD.status = 'confirmed') AND btrim(NEW.change_reason) = '' THEN
                RAISE EXCEPTION 'A reason is required';
            END IF;
        END IF;
        NEW.version := OLD.version + 1;
    END IF;
    NEW.updated_at := now();
    RETURN NEW;
END;
$$;
DROP TRIGGER IF EXISTS task_guard ON teampulse.tasks;
CREATE TRIGGER task_guard BEFORE INSERT OR UPDATE ON teampulse.tasks
    FOR EACH ROW EXECUTE FUNCTION teampulse.guard_task();

CREATE OR REPLACE FUNCTION teampulse.record_task_history() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO teampulse.task_history(task_id,actor_id,old_data,new_data,reason)
    VALUES (NEW.id,NEW.changed_by,CASE WHEN TG_OP = 'UPDATE' THEN to_jsonb(OLD) END,to_jsonb(NEW),NEW.change_reason);
    RETURN NEW;
END;
$$;
DROP TRIGGER IF EXISTS task_history_record ON teampulse.tasks;
CREATE TRIGGER task_history_record AFTER INSERT OR UPDATE ON teampulse.tasks
    FOR EACH ROW EXECUTE FUNCTION teampulse.record_task_history();

CREATE OR REPLACE FUNCTION teampulse.submit_task(p_task uuid,p_actor uuid,p_version integer,p_note text,p_evidence uuid[] DEFAULT '{}')
RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE t teampulse.tasks; submission uuid;
BEGIN
    SELECT * INTO t FROM teampulse.tasks WHERE id = p_task FOR UPDATE;
    IF NOT FOUND OR t.assignee_id <> p_actor OR t.version <> p_version OR t.status <> 'in_progress' THEN
        RAISE EXCEPTION 'Task changed or the actor cannot submit it';
    END IF;
    IF EXISTS (SELECT 1 FROM unnest(p_evidence) e(id) WHERE NOT EXISTS (
        SELECT 1 FROM teampulse.evidence WHERE id = e.id AND group_id = t.group_id
            AND (task_id IS NULL OR task_id = t.id))) THEN
        RAISE EXCEPTION 'Evidence must belong to this group and task';
    END IF;
    INSERT INTO teampulse.submissions(group_id,task_id,submitted_by,task_version,note,evidence_snapshot)
        SELECT t.group_id,t.id,p_actor,t.version+1,p_note,
            coalesce(jsonb_agg(to_jsonb(e) || jsonb_build_object('file',to_jsonb(f)) ORDER BY e.id),'[]'::jsonb)
        FROM teampulse.evidence e LEFT JOIN teampulse.files f ON f.id=e.file_id
        WHERE e.id = ANY(p_evidence)
        RETURNING id INTO submission;
    INSERT INTO teampulse.submission_evidence(group_id,submission_id,evidence_id)
        SELECT DISTINCT t.group_id,submission,e FROM unnest(p_evidence) e;
    UPDATE teampulse.tasks SET status='in_review',changed_by=p_actor,change_reason=p_note WHERE id=t.id;
    RETURN submission;
END;
$$;

CREATE OR REPLACE FUNCTION teampulse.review_submission(p_submission uuid,p_actor uuid,p_decision text,p_reason text DEFAULT '')
RETURNS void LANGUAGE plpgsql AS $$
DECLARE s teampulse.submissions; t teampulse.tasks;
BEGIN
    SELECT * INTO s FROM teampulse.submissions WHERE id=p_submission;
    IF NOT FOUND THEN RAISE EXCEPTION 'Submission not found'; END IF;
    SELECT * INTO t FROM teampulse.tasks WHERE id=s.task_id FOR UPDATE;
    IF t.status <> 'in_review' OR t.version <> s.task_version OR t.reviewer_id <> p_actor THEN
        RAISE EXCEPTION 'Task changed or the actor cannot review it';
    END IF;
    INSERT INTO teampulse.reviews(submission_id,reviewer_id,decision,reason)
        VALUES (s.id,p_actor,p_decision,CASE WHEN t.assignee_id=p_actor
            THEN concat('Single-member self-review. ',p_reason) ELSE p_reason END);
    UPDATE teampulse.tasks SET status=CASE p_decision WHEN 'accepted' THEN 'confirmed' ELSE 'changes_requested' END,
        changed_by=p_actor,change_reason=p_reason WHERE id=t.id;
END;
$$;

CREATE OR REPLACE FUNCTION teampulse.exit_group(p_group uuid,p_actor uuid,p_target uuid)
RETURNS void LANGUAGE plpgsql AS $$
DECLARE leader uuid;
BEGIN
    SELECT leader_id INTO leader FROM teampulse.groups WHERE id=p_group FOR UPDATE;
    IF leader IS NULL OR (p_actor <> p_target AND p_actor <> leader) OR NOT EXISTS (
        SELECT 1 FROM teampulse.members WHERE group_id=p_group AND user_id=p_actor AND exited_at IS NULL
    ) THEN RAISE EXCEPTION 'The actor cannot remove this member'; END IF;
    UPDATE teampulse.members SET exited_at=now(),exit_kind=CASE WHEN p_actor=p_target THEN 'left' ELSE 'removed' END
        WHERE group_id=p_group AND user_id=p_target AND exited_at IS NULL;
    IF NOT FOUND THEN RAISE EXCEPTION 'Active member not found'; END IF;
    UPDATE teampulse.notification_outbox SET status='cancelled'
        WHERE group_id=p_group AND recipient_id=p_target AND status IN ('pending','processing');
    UPDATE teampulse.reminder_rules SET enabled=false WHERE group_id=p_group AND recipient_id=p_target;
END;
$$;

CREATE OR REPLACE FUNCTION teampulse.prevent_history_change() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    RAISE EXCEPTION 'Historical records are append-only';
END;
$$;
DROP TRIGGER IF EXISTS submissions_immutable ON teampulse.submissions;
CREATE TRIGGER submissions_immutable BEFORE UPDATE OR DELETE ON teampulse.submissions FOR EACH ROW EXECUTE FUNCTION teampulse.prevent_history_change();
DROP TRIGGER IF EXISTS reviews_immutable ON teampulse.reviews;
CREATE TRIGGER reviews_immutable BEFORE UPDATE OR DELETE ON teampulse.reviews FOR EACH ROW EXECUTE FUNCTION teampulse.prevent_history_change();
DROP TRIGGER IF EXISTS history_immutable ON teampulse.task_history;
CREATE TRIGGER history_immutable BEFORE UPDATE OR DELETE ON teampulse.task_history FOR EACH ROW EXECUTE FUNCTION teampulse.prevent_history_change();

CREATE OR REPLACE VIEW teampulse.group_progress AS
SELECT g.id AS group_id,count(t.id) FILTER (WHERE t.status <> 'cancelled') AS total_tasks,
    count(t.id) FILTER (WHERE t.status='confirmed') AS confirmed_tasks,
    round(100.0 * count(t.id) FILTER (WHERE t.status='confirmed') /
        nullif(count(t.id) FILTER (WHERE t.status <> 'cancelled'),0),2) AS progress_percent
FROM teampulse.groups g LEFT JOIN teampulse.tasks t ON t.group_id=g.id GROUP BY g.id;
CREATE OR REPLACE VIEW teampulse.task_deadlines AS
-- Keep the original column order when setup replays this view after migration 003.
SELECT t.id,t.group_id,t.title,t.description,t.scope_note,t.assignee_id,t.reviewer_id,
       t.due_at,t.status,t.version,t.changed_by,t.change_reason,t.created_at,t.updated_at,
       (t.due_at < now() AND t.status NOT IN ('confirmed','cancelled')) AS is_overdue
FROM teampulse.tasks t;
INSERT INTO public.teampulse_migrations(version) VALUES (2) ON CONFLICT DO NOTHING;
COMMIT;
