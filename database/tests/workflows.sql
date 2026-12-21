-- This test always rolls back its sample data on success.
BEGIN;
CREATE FUNCTION pg_temp.expect_error(statement text, fragment text) RETURNS void LANGUAGE plpgsql AS $$
DECLARE failed boolean := false;
BEGIN
    BEGIN
        EXECUTE statement;
    EXCEPTION WHEN OTHERS THEN
        IF position(fragment IN SQLERRM) = 0 THEN RAISE; END IF;
        failed := true;
    END;
    IF NOT failed THEN RAISE EXCEPTION 'Expected an error containing % for %',fragment,statement; END IF;
END;
$$;
DO $$
DECLARE
    a uuid; b uuid; c uuid; g uuid; h uuid; t uuid; f uuid; e uuid; s uuid;
    task_version integer; progress numeric; child uuid;
BEGIN
    INSERT INTO teampulse.users(email,display_name) VALUES ('leader-db-test@example.invalid','Leader test') RETURNING id INTO a;
    INSERT INTO teampulse.users(email,display_name) VALUES ('member-db-test@example.invalid','Member test') RETURNING id INTO b;
    INSERT INTO teampulse.users(email,display_name) VALUES ('other-db-test@example.invalid','Other test') RETURNING id INTO c;
    INSERT INTO teampulse.groups(name,created_by,leader_id) VALUES ('DB test',a,a) RETURNING id INTO g;
    ASSERT EXISTS (SELECT 1 FROM teampulse.members WHERE group_id=g AND user_id=a), 'Creator membership';
    SELECT progress_percent INTO progress FROM teampulse.group_progress WHERE group_id=g;
    ASSERT progress IS NULL, 'Empty group progress must be unavailable';
    INSERT INTO teampulse.members(group_id,user_id) VALUES (g,b);
    INSERT INTO teampulse.groups(name,created_by,leader_id) VALUES ('Other group',c,c) RETURNING id INTO h;
    INSERT INTO teampulse.tasks(group_id,title,assignee_id,reviewer_id,changed_by)
        VALUES (g,'Leader can receive a task',a,b,a) RETURNING id INTO t;
    PERFORM pg_temp.expect_error(format('UPDATE teampulse.tasks SET reviewer_id=%L WHERE id=%L',a,t),'Choose another');
    PERFORM pg_temp.expect_error(format('UPDATE teampulse.tasks SET status=''confirmed'' WHERE id=%L',t),'Invalid task status');
    UPDATE teampulse.tasks SET status='in_progress' WHERE id=t AND version=1;
    ASSERT (SELECT version=2 FROM teampulse.tasks WHERE id=t), 'Task version increment';
    UPDATE teampulse.tasks SET status='blocked',change_reason='Dependency' WHERE id=t AND version=1;
    ASSERT NOT FOUND, 'Stale updates must affect zero rows';
    PERFORM pg_temp.expect_error(format('SELECT teampulse.exit_group(%L,%L,%L)',g,a,a),'Transfer leadership');
    PERFORM pg_temp.expect_error(format('SELECT teampulse.exit_group(%L,%L,%L)',g,a,b),'Reassign open tasks');
    PERFORM pg_temp.expect_error(format('SELECT teampulse.exit_group(%L,%L,%L)',g,c,b),'cannot remove');
    INSERT INTO teampulse.files(group_id,uploaded_by,original_name,relative_path,storage_key,media_type,byte_size)
        VALUES (g,a,'empty.txt','report/empty.txt','db-test/empty','text/plain',0) RETURNING id INTO f;
    INSERT INTO teampulse.evidence(group_id,task_id,submitted_by,file_id,description)
        VALUES (g,t,a,f,'A zero-byte file can be flagged by the backend') RETURNING id INTO e;
    PERFORM pg_temp.expect_error(format('INSERT INTO teampulse.evidence(group_id,submitted_by,file_id) VALUES (%L,%L,%L)',h,c,f),'foreign key');
    PERFORM pg_temp.expect_error(format('SELECT teampulse.submit_task(%L,%L,2,''bad actor'')',t,b),'cannot submit');
    INSERT INTO teampulse.tasks(group_id,title,assignee_id,reviewer_id,changed_by,parent_id)
        VALUES (g,'Child',a,b,a,t) RETURNING id INTO child;
    PERFORM pg_temp.expect_error(format('UPDATE teampulse.tasks SET depends_on=%L,change_reason=''cycle'' WHERE id=%L',t,child),'Circular');
    PERFORM pg_temp.expect_error(format('UPDATE teampulse.tasks SET parent_id=%L,change_reason=''cycle'' WHERE id=%L',child,t),'Circular');
    PERFORM pg_temp.expect_error(format('SELECT teampulse.submit_task(%L,%L,2,''too early'')',t,a),'Unfinished child');
    UPDATE teampulse.tasks SET status='cancelled',change_reason='No longer required' WHERE id=child;
    s := teampulse.submit_task(t,a,2,'Review this file',ARRAY[e]);
    ASSERT EXISTS (SELECT FROM teampulse.pending_reviews WHERE task_id=t AND NOT warning), 'New submission is not overdue';
    PERFORM pg_temp.expect_error(format('INSERT INTO teampulse.tasks(group_id,title,assignee_id,reviewer_id,changed_by,parent_id)
        VALUES (%L,''Late child'',%L,%L,%L,%L)',g,a,b,a,t),'Parent task is locked');
    ASSERT (SELECT status='in_review' FROM teampulse.tasks WHERE id=t), 'Submit status';
    ASSERT (SELECT jsonb_array_length(evidence_snapshot)=1 FROM teampulse.submissions WHERE id=s), 'Evidence snapshot';
    ASSERT (SELECT progress_percent=0 FROM teampulse.group_progress WHERE group_id=g), 'Submission must not count as completion';
    PERFORM pg_temp.expect_error(format('SELECT teampulse.review_submission(%L,%L,''accepted'')',s,a),'cannot review');
    PERFORM teampulse.review_submission(s,b,'changes_requested','Add content');
    UPDATE teampulse.tasks SET status='in_progress',changed_by=a WHERE id=t RETURNING version INTO task_version;
    PERFORM pg_temp.expect_error(format('SELECT teampulse.review_submission(%L,%L,''accepted'')',s,b),'cannot review');
    s := teampulse.submit_task(t,a,task_version,'Updated',ARRAY[e]);
    PERFORM teampulse.review_submission(s,b,'accepted','Checked');
    ASSERT (SELECT progress_percent=100 FROM teampulse.group_progress WHERE group_id=g), 'Accepted task counts';
    PERFORM pg_temp.expect_error(format('SELECT teampulse.review_submission(%L,%L,''accepted'')',s,b),'cannot review');
    PERFORM pg_temp.expect_error(format('UPDATE teampulse.submissions SET note=''edited'' WHERE id=%L',s),'append-only');
    PERFORM teampulse.exit_group(g,b,b);
    ASSERT (SELECT exited_at IS NOT NULL FROM teampulse.members WHERE group_id=g AND user_id=b), 'Soft member exit';
    ASSERT (SELECT count(*) >= 6 FROM teampulse.task_history WHERE task_id=t), 'Task history';
    -- The group leader is still an active member after all operations.
    SET CONSTRAINTS ALL IMMEDIATE;
END;
$$;
ROLLBACK;
