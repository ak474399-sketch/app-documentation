# Product coverage
Label each area applicable, inapplicable with a reason, or missing evidence. Unknown integrations are not proven absent.

## Core
1. Define the user, situation, problem, outcome, alternatives, product stage, exclusions and platform differences. Version any competitive evidence.
2. Map roles and permissions, tabs, routes, deep links, back behavior, external launches, post-login return, reentry and state persistence.
3. Walk through installation, cold start, resume, onboarding, consent, withdrawal, denial and permission retry. Separate system dialogs from app prompts and specify priority.
4. For each rule capture actor, prerequisites, validation, trigger, transitions, writes, side effects, errors, recovery, exit, limits, pages and tests. Diagram critical paths or tabulate transitions.
5. Cover guest migration, sign-in, switching, merge, logout, deletion, ownership, keys, ordering, offline queues, conflicts, backup, restoration and time zones.
6. Apply design.md. Specify copy variables, missing values, plurals, fallback locales, overflow, provenance and rights.
7. Document method, route, caller, authentication, minimal sanitized payloads, errors, timeout, retries, idempotency, cache, compatibility, client/server authority, sensitivity, retention and deletion.
8. Define metric numerator, denominator, window, time zone, filters and deduplication. List event triggers, field types, allowed values, consent, prohibited data and verification. Cover experiment assignment, exclusions, exit and rollback.
9. Separate targets from measurements for startup, first interaction, payload size, degraded networks, memory, battery, accessibility and low-end devices. Specify build, device and sample count.
10. Separate test and production identities. Record least privilege, export, deletion, vendors, age restrictions and abuse alerts. Escalate jurisdictional decisions to qualified reviewers.
11. Write Given/When/Then tests with platform, priority, recovery, evidence, blockers and retest status. Include build, signing class, migration, staged rollout, monitoring, stop conditions, rollback, compatibility and dated decisions.

## Conditional modules
- Ads: placement, safe areas, triggers, inventory, in-flight requests, replenishment, no fill, paid users and dismissal. Trace eligibility through callbacks, validation, reward, replay and compensation. Cite approval for every cap, frequency and retry policy.
- Payments: products, regions, currencies, trials, renewal, cancellation, refunds, restoration, delayed delivery and conflicting entitlements. Include inventory, addresses, shipping, tax and returns for physical goods.
- Engagement: notification delivery, channels, consent, timing, time zones, foreground behavior, opt-out, reboot, duplicates and destinations. Separate widgets, persistent cards and overlays.
- AI and media: inputs, context, model boundaries, streaming interruption, moderation, charging point, fallback, audio focus, transcription, cancellation and recording retention.
- Content and community: search, sorting, pagination, drafts, publishing, reporting, blocking, moderation and appeals.
- Tools and devices: import, export, irreversible actions, undo, system access, pairing, firmware, location accuracy and background limits.
- Enterprise: tenant isolation, invitations, approvals, audit, revocation and sync conflicts. Record specialist review for regulated domains.
