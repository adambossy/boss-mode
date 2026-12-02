**Most needs attention: the mobile payments rollout.** Two of the four checkout PRs are merged, and Tomás's [harbor-labs/harbor-app#512 · feat(pay): [checkout 3/4] card…](https://github.com/harbor-labs/harbor-app/pull/512) blocks the rest. It has conflicts, fails `e2e-checkout`, and adds about 4.1k lines. [harbor-labs/harbor-app#515 · feat(pay): receipts](https://github.com/harbor-labs/harbor-app/pull/515) and [harbor-labs/harbor-app#517 · feat(pay): [checkout 4/4] refunds UI…](https://github.com/harbor-labs/harbor-app/pull/517) are stacked on it. No real customer has paid through Apple Pay in prod yet ([ops thread](https://harbor.slack.com/archives/C0PAY/p1764590000)). Finance needs a new launch date.

**Shipped**

- **Priya:** failed invoice deliveries now stop after 5 retries and alert the owner ([HB-310](https://linear.app/harbor/issue/HB-310), [harbor-labs/harbor-app#498](https://github.com/harbor-labs/harbor-app/pull/498)). Also the CSV column presets ([harbor-labs/harbor-app#501](https://github.com/harbor-labs/harbor-app/pull/501)) and the export preview in dark mode ([harbor-labs/harbor-app#505 · feat(export): dark mode prev…](https://github.com/harbor-labs/harbor-app/pull/505)); no customer has the flag yet.
- **Wen:** S3 delivery to customer buckets ([HB-203](https://linear.app/harbor/issue/HB-203), [harbor-labs/harbor-app#470 · feat(export): s3 delivery to customer bucket…](https://github.com/harbor-labs/harbor-app/pull/470)), and UTC filenames ([harbor-labs/harbor-app#420](https://github.com/harbor-labs/harbor-app/pull/420)).
- **Sam:** bulk archive ([harbor-labs/harbor-app#490](https://github.com/harbor-labs/harbor-app/pull/490), [harbor-labs/harbor-app#493](https://github.com/harbor-labs/harbor-app/pull/493)), and the audit log export ([HB-288](https://linear.app/harbor/issue/HB-288)).
- **Tomás:** checkout steps 1 and 2 ([harbor-labs/harbor-app#506](https://github.com/harbor-labs/harbor-app/pull/506), [harbor-labs/harbor-app#509 · feat(pay): [checkout 2/4] addr…](https://github.com/harbor-labs/harbor-app/pull/509)).
- **Dana:** nothing merged. Dana is out Nov 30 to Dec 4.

**In flight**

- **Priya:** invoice templates per customer ([HB-322](https://linear.app/harbor/issue/HB-322), [harbor-labs/harbor-app#520](https://github.com/harbor-labs/harbor-app/pull/520)), waiting on design review since Nov 27.
- **Sam:** restore from archive ([harbor-labs/harbor-app#521](https://github.com/harbor-labs/harbor-app/pull/521)), approved, unmerged since Nov 28.
