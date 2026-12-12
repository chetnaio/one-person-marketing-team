# Deliverability facts

checked: 2026-12-12 · good-for: 180 days · how to re-check: search "Google email sender guidelines", "Yahoo sender best practices" and "RFC 8058 one-click unsubscribe" and update.

- Google's sender guidelines ask anyone sending 5,000+ messages a day to Gmail to authenticate with SPF, DKIM and DMARC, support one-click unsubscribe (RFC 8058) for marketing mail and keep spam rates in Postmaster Tools under 0.3%. Source: https://support.google.com/a/answer/81126
- Yahoo published matching requirements for bulk senders. Source: https://senders.yahooinc.com/best-practices/
- One-click unsubscribe uses the `List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click` headers. Source: https://www.rfc-editor.org/rfc/rfc8058
- Working limits I use (not platform rules): 30 new cold emails per inbox per day, 3 inboxes per domain, 2 to 3 weeks of warm-up, pause at 3% bounces.
