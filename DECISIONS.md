# BunkWise 2.0 — Architecture Decisions

A lightweight log of key design decisions and the reasons behind them.

## ADR-001: Modular Monolith Backend
- **Decision:** Build one Django backend split into clear feature apps (`accounts`, `academics`, `timetable`, `attendance`, etc.) rather than microservices.
- **Why:** Microservices add networking and deployment complexity that a solo developer doesn't need.

## ADR-002: Thin Views, Business Logic in Services
- **Decision:** Keep API views thin; put data-changing actions in `services.py` and read queries in `selectors.py`.
- **Why:** So the web app, background jobs, and any future client share the exact same rules.

## ADR-003: Never Store Attendance Percentages
- **Decision:** Store raw attendance counts and dated `ClassSession` / `AttendanceRecord` rows only. Calculate percentages on the fly using exact fractions or integers.
- **Why:** Stored percentages drift out of sync when past records are edited, and floating-point math can shift `floor`/`ceil` results by one class.

## ADR-004: Separate `TimetableSlot` and `ClassSession` Tables
- **Decision:** Weekly schedule rules live in `TimetableSlot` (with `valid_from` / `valid_to`); actual dated classes live in `ClassSession`.
- **Why:** Changing a timetable ends the old slot and starts a new one without rewriting historical classes or breaking past attendance.

## ADR-005: Strict Attendance Privacy in Groups
- **Decision:** Shared timetables are copied into a student's personal timetable with a link back to the source. Attendance records never enter the group.
- **Why:** No group admin or member should ever be able to read another student's attendance.

## ADR-006: UUID Primary Keys & Idempotent Sync
- **Decision:** Use UUID `id` fields on every table and a unique `operation_id` (`SyncOperation`) for offline changes.
- **Why:** Phones can create records offline without ID clashes, and resending a queued change has no duplicate effect.

## ADR-007: Excluded Scope
- **Decision:** Explicitly exclude shared notes/PYQs/lab manuals, chatbots, server-side college portal logins (no storing college passwords), and a native mobile app.
- **Why:** Prevents scope creep and avoids unnecessary security/privacy risk.
```[cite: 1, 2]