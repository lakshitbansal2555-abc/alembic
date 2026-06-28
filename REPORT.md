# Task 7 Report: Why ALTER TABLE in Production is Dangerous & How Alembic Solves It

## Why Running ALTER TABLE Directly in Production is Dangerous

Running `ALTER TABLE` directly in a production database is risky for several critical reasons:

**1. No Coordination with Code Deployments**
Code and database schema must change together. If you add a `bio` column to the database but the old app code is still running (before deployment), it may either crash trying to insert without the column, or insert null/garbage values. Conversely, if you deploy new code first that expects the column — but the migration hasn't run yet — the app throws errors immediately.

**2. No Rollback Mechanism**
A raw `ALTER TABLE ADD COLUMN` has no "undo". If something goes wrong — the column has the wrong type, a constraint breaks existing data, or the deployment fails — you're stuck manually writing reverse SQL under pressure, during an outage.

**3. No Audit Trail**
There's no record of who changed what, when, or why. Teammates checking out the codebase have no way to know what the current database schema should look like. This causes "works on my machine" problems and makes onboarding difficult.

**4. Risk of Data Loss**
`ALTER TABLE DROP COLUMN` permanently destroys data. Without a versioned migration system, there's no controlled process to prevent accidental destructive operations.

---

## How Alembic Solves These Problems

**1. Versioned Migration Files (like Git for your schema)**
Every schema change is a Python file with a unique revision ID. These files live in version control alongside your code, so schema and code changes are always deployed together.

**2. upgrade() and downgrade() Functions**
Every migration must implement both directions. This guarantees a rollback path always exists. Running `alembic downgrade -1` safely reverts the last change.

**3. alembic_version Table**
Alembic stores the current revision in the database itself. Running `alembic current` instantly shows what version the database is on, and `alembic history` shows the full changelog.

**4. Autogenerate**
`alembic revision --autogenerate` compares your SQLAlchemy models against the actual database and writes the migration code automatically — reducing human error.

**5. CI/CD Integration**
Teams run `alembic upgrade head` as part of deployment pipelines, ensuring schema and code are always in sync across dev, staging, and production environments.

---

## Summary

Alembic transforms database schema management from a dangerous, manual, undocumented process into a safe, versioned, reversible workflow — the same discipline that Git brought to source code.
