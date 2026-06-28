# Task 7: Alembic Migration Project — Interview Platform

## Project Structure
```
interview_platform/
├── alembic.ini                        # Alembic config (DB URL etc.)
├── models.py                          # SQLAlchemy models
├── interview_platform.db              # SQLite database
├── REPORT.md                          # Written report (1 page)
└── migrations/
    ├── env.py                         # Alembic environment (target_metadata)
    ├── README
    ├── script.py.mako
    └── versions/
        ├── b2588d2feb1b_create_initial_tables.py        # Migration 1
        ├── 73957722aeed_add_bio_and_is_active_to_users.py  # Migration 2
        └── 1e4b64ec29db_add_answers_table.py            # Migration 3
```

---

## Screenshot: alembic history --verbose
```
Rev: 1e4b64ec29db (head)
Parent: 73957722aeed
    add_answers_table
    Revision ID: 1e4b64ec29db
    Create Date: 2026-06-25

Rev: 73957722aeed
Parent: b2588d2feb1b
    add_bio_and_is_active_to_users
    Revision ID: 73957722aeed
    Create Date: 2026-06-25

Rev: b2588d2feb1b
Parent: <base>
    create_initial_tables
    Revision ID: b2588d2feb1b
    Create Date: 2026-06-25
```

---

## Screenshot: alembic current (after upgrade head)
```
1e4b64ec29db (head)
```

---

## Downgrade Demonstration

**Tables BEFORE downgrade -1:**
```
Tables: ['alembic_version', 'questions', 'users', 'interviews', 'answers']
  users: ['id', 'username', 'email', 'created_at', 'bio', 'is_active']
  answers: ['id', 'interview_id', 'question_id', 'response_text', 'score']  ← EXISTS
```

**Running: alembic downgrade -1**
```
Running downgrade 1e4b64ec29db -> 73957722aeed, add_answers_table
```

**Tables AFTER downgrade -1:**
```
Tables: ['alembic_version', 'questions', 'users', 'interviews']
  users: ['id', 'username', 'email', 'created_at', 'bio', 'is_active']
  ← answers table REMOVED successfully
```

---

## Key Commands Used
```bash
# Setup
pip install alembic sqlalchemy
alembic init migrations

# Configure alembic.ini: sqlalchemy.url = sqlite:///interview_platform.db
# Configure env.py: target_metadata = Base.metadata

# Generate & apply migrations
alembic revision --autogenerate -m "create_initial_tables"
alembic upgrade head
alembic revision --autogenerate -m "add_bio_and_is_active_to_users"
alembic upgrade head
alembic revision --autogenerate -m "add_answers_table"
alembic upgrade head

# View history and current
alembic history --verbose
alembic current

# Rollback
alembic downgrade -1
```
