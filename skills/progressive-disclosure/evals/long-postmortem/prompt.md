make a progressive disclosure version of this postmortem and save it to ./summary.md

On November 18 between 14:02 and 15:47 UTC, about 31% of checkout requests on the web store failed with HTTP 502. The cause was a change to the `payments-gateway` connection pool, merged in PR 2214, that lowered `max_idle_conns` from 200 to 20 to cut memory use on the gateway pods. Under normal afternoon load the gateway opened new TLS connections to the card processor faster than the processor's rate limit allowed, so the processor started refusing handshakes and the gateway returned 502s to the storefront.

Alerting fired at 14:09 on the checkout error-rate monitor, and Priya Raman was paged as on-call. She first suspected the storefront deploy that had gone out at 13:55, and rolled it back at 14:31. The error rate did not change. At 15:05 Marco Silva noticed handshake-refused errors in the gateway logs and connected them to PR 2214. The pool change was reverted at 15:38, and the error rate returned to baseline by 15:47.

About 4,100 orders failed during the window. Support estimates that 60% of those customers retried successfully within the hour. Finance puts lost revenue at roughly $48,000, before retries are counted.

Three things made the incident longer than it needed to be. The gateway dashboard did not show TLS handshake failures, so the first responder had no signal pointing at the gateway. The storefront deploy at 13:55 was a plausible but wrong suspect, and rolling it back cost 22 minutes. The pool change had been load-tested only at night-time traffic levels, which never hit the processor's rate limit.

Action items: add handshake-failure rate to the gateway dashboard and alert on it (owner: Marco, due December 2). Require load tests for gateway config changes to run at peak traffic (owner: Priya, due December 9). Ask the card processor whether our rate limit can be raised, and document the current limit in the gateway runbook (owner: Lena Ortiz, due December 5). Keep `max_idle_conns` at 200 until the memory work is redone with the rate limit in mind.
