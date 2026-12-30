# BunkWise 2.0

A privacy-first academic attendance tracker and collaborative timetable platform for students. Each student owns their private attendance records while sharing timetables, holidays, announcements, and verified lecture updates through groups.

## Tech Stack
- **Backend:** Python 3.12+, Django 5.2 LTS, Django REST Framework, `drf-spectacular`, `django-allauth`
- **Database:** PostgreSQL 16+ (SQLite optional for quick local setup)
- **Frontend:** React, TypeScript, Vite, TanStack Query, Recharts, `vite-plugin-pwa`, Dexie (IndexedDB)
- **Background Jobs (Increment 5+):** Celery, Redis
- **Testing & Ops:** pytest, Vitest, Playwright, Docker, GitHub Actions

## Build Order (Increments)
We build one increment at a time — folders and tools are only added when their increment starts:
0. **Setup & Design** — Git, Docker basics, docs
1. **Accounts & Academics** — `accounts`, `academics` (Django, DRF)
2. **Timetable & Attendance** — `timetable`, `attendance` (dates, transactions)
3. **Calculations & Planner** — attendance engine, bunk planner (unit testing)
4. **Groups** — independent groups, shared timetables (permissions)
5. **Communication & Jobs** — announcements, voting, notifications (Celery, Redis)
6. **Offline & PWA** — service worker, IndexedDB sync
- **Later:** imports, events, chat

## Local Development
*(Will be filled in as Increment 1 is set up.)*
- Copy `.env.example` to `.env` and fill in local values.
- Never commit `.env`, secrets, or real student data.

## Documentation
- `docs/DECISIONS.md` — Architecture and design decisions (ADRs)
- `AGENTS.md` — Rules for AI coding assistants working on this repo
```[cite: 1, 2]