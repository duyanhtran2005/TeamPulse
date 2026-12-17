BEGIN;
SELECT pg_advisory_xact_lock(71020261212);
INSERT INTO teampulse.users(email,display_name) VALUES
    ('duy@example.invalid','Duy'),('khanh@example.invalid','Khánh'),
    ('dung@example.invalid','Dũng'),('tien@example.invalid','Tiên'),
    ('trang@example.invalid','Trang'),('khoa@example.invalid','Khoa')
ON CONFLICT (email) DO NOTHING;
DO $$
DECLARE leader uuid; khanh uuid; demo_group uuid;
BEGIN
    IF EXISTS (SELECT 1 FROM teampulse.groups WHERE name='TeamPulse · Dữ liệu mẫu' AND course='DEMO') THEN RETURN; END IF;
    SELECT id INTO leader FROM teampulse.users WHERE email='duy@example.invalid';
    SELECT id INTO khanh FROM teampulse.users WHERE email='khanh@example.invalid';
    INSERT INTO teampulse.groups(name,course,created_by,leader_id)
        VALUES ('TeamPulse · Dữ liệu mẫu','DEMO',leader,leader) RETURNING id INTO demo_group;
    INSERT INTO teampulse.members(group_id,user_id)
        SELECT demo_group,id FROM teampulse.users
        WHERE email IN ('khanh@example.invalid','dung@example.invalid','tien@example.invalid','trang@example.invalid','khoa@example.invalid');
    INSERT INTO teampulse.tasks(group_id,title,assignee_id,reviewer_id,changed_by,due_at) VALUES
        (demo_group,'Đối chiếu số liệu báo cáo',khanh,leader,leader,now()+interval '3 days'),
        (demo_group,'Kiểm tra bộ bàn giao',leader,khanh,leader,now()+interval '4 days');
    INSERT INTO teampulse.reminder_rules(group_id,task_id,recipient_id,minutes_before)
        SELECT demo_group,id,assignee_id,1440 FROM teampulse.tasks WHERE group_id=demo_group;
END;
$$;
COMMIT;
