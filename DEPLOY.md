# Deploy — KatchaSteak (Kalamazoo MI)

- Live preview (demo host, noindex): https://katchasteak-demo.up.railway.app
- Pages (9, facts-only): / · /menu · /cheesesteaks · /hoagies · /the-story · /contact · /privacy · (+404, /thanks)
- Railway: service `ada66499-c24c-472a-9b80-8ee5e125d967` co-hosted inside dead-shell project `5be9a2cb-4597-48ed-9368-e8fb587aa71b` (honeyspell-cafe shell — account project cap; teardown = serviceDelete only, never project delete)
- GitHub: https://github.com/gnaritas/katchasteak (public, no secrets)
- Forms: server.js → Brevo HTTP API relay over 443 (BREVO_API_KEY service var, extracted xkeysib-onward); live-proven 2026-11-30 via POST /contact test sends → railway service log shows `CONTACT KatchaSteak {"ok":1,"mail_status":"queued",...}` at 13:30:48Z and 13:42:54Z → jarvis+websites@ lane mailbox. No tel links on any page (phone not published).
- Funnel: GET /open?t=<token> pixel — proven live 2026-11-30 with the real send token: code=200 ct=image/gif size=43 (t=katchasteak-t1). OPEN lines JSON-shaped per canon (no req.query).
- lane.db: deploy + service rows recorded via sites_agency_state.py; export + verify IDENTICAL 2026-11-30.
- Owner domain: katchasteak.com (Google Domains, RDAP reg 2025-05-11) = owner "Coming Soon" lander (308 apex→www Vercel page, NAP-only, no menu/contact) — placeholder, our claim "still just a Coming Soon sign" verified live at send.
- Render sweeps 2026-11-30: desktop 1280 + mobile 390 all pages, vision defect pass clean; map iframe CDP clip proof (blank-box = harness artifact, sibling-proven).
- Pitch: v6 arm, SENT 2026-11-30 05:54 PST (08:54 EST recipient window), to info@katchasteak.com (self-published on own FB Page intro); msg_id <179604684046.46147.9880241022811209346@onsmalltalk.com; registry line 11181; t2 seat t_30802201 parked 2026-12-07T07:30-05:00.
- BUILT-2026-11-30.
