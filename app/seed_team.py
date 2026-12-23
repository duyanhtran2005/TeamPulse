"""Create six local demo accounts and a shared team."""
import argparse
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

from server import ROOT, initialize_database, password_hash


def create_team(database, accounts_file):
    if accounts_file.exists():
        raise ValueError("Tệp tài khoản đã tồn tại. Chọn tên tệp khác để tránh ghi đè.")
    people = [("khoa", "Khoa"), ("trang", "Trang"), ("duy", "Duy"),
              ("tien", "Tiên"), ("khanh", "Khánh"), ("dung", "Dũng")]
    initialize_database(database)
    credentials = []
    with closing(sqlite3.connect(database)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        for username, name in people:
            if db.execute("SELECT 1 FROM users WHERE username=?", (username,)).fetchone():
                raise ValueError(f"Tài khoản {username} đã tồn tại.")
            password = username.capitalize() + "@" + secrets.token_hex(4)
            salt = secrets.token_hex(16)
            uid = db.execute("INSERT INTO users(name,username,salt,password,email) VALUES(?,?,?,?,?)",
                             (name, username, salt, password_hash(password, salt),
                              username + "@example.invalid")).lastrowid
            credentials.append((uid, name, username, password))
        lead = next(person[0] for person in credentials if person[2] == "khanh")
        tid = db.execute("INSERT INTO teams(name,creator_id,invite,description) VALUES(?,?,?,?)",
                         ("TeamPulse · Nhóm 6 thành viên", lead, secrets.token_urlsafe(24),
                          "Khoa, Trang, Duy, Tiên, Khánh và Dũng cùng thực hiện đồ án.")).lastrowid
        db.executemany("INSERT INTO members VALUES(?,?,?)",
                       [(tid, uid, "lead" if uid == lead else "member") for uid, _, _, _ in credentials])
        accounts_file.parent.mkdir(parents=True, exist_ok=True)
        accounts_file.write_text("TEAM PULSE — TÀI KHOẢN DEMO LOCAL\nhttp://127.0.0.1:8767/\n\n" +
                                 "\n".join(f"{name} | {username} | {password}" for _, name, username, password in credentials) +
                                 "\n\nKhánh là trưởng nhóm. Các tài khoản còn lại là thành viên.\n",
                                 encoding="utf-8")
    return tid


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", type=Path, default=ROOT / "data" / "teampulse_demo.sqlite3")
    parser.add_argument("--accounts-file", type=Path, required=True)
    args = parser.parse_args()
    print("Created six accounts and team", create_team(args.db, args.accounts_file))
