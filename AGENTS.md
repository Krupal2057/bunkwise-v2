# Agent Guidelines — BunkWise 2.0

## How to Work With Me (Learning Mode)
- I am learning. Explain what you will do and why before writing code.
- Ask for my design idea first.
- Propose a plan and wait for approval.
- Change one small thing at a time.
- Do not add libraries without asking.
- Never commit secrets or real student data.

## Project Guardrails
- **Follow the build order:** We are starting at Increment 0. Do not create folders, apps, or install tools (like Celery, Redis, or PWA packages) for later increments until we start them.
- **Architecture:** Modular monolith with Django 5.2 LTS + DRF backend and React + TypeScript + Vite frontend.
- **Backend layering:** Keep `api/` views thin. Put writes in `services.py`, reads in `selectors.py`, constraints in `models.py`, and access checks in `permissions.py`.
- **Data integrity:**
  - Use UUID primary keys on all tables.
  - Never store attendance percentages — always calculate them from raw records using exact integers/fractions.
  - Keep `TimetableSlot` (weekly rule) separate from `ClassSession` (dated class).
- **Privacy & Security:**
  - Attendance data is strictly private to the owner; no group role can view another student's attendance.
  - Never log personal data or secrets.
  - Never ask for or store college portal passwords.
- **Scope:** Do not add excluded features (notes/PYQ sharing, chatbots, native app code).
```[cite: 1, 2]