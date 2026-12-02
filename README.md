# SAAF organization community files

This repository holds shared community guidance for the SAAF-Project GitHub
organization. It is a documentation repository, not an agent, scanner or deployment.

## Published documents

| File | Purpose |
|---|---|
| [`SECURITY.md`](SECURITY.md) | The existing Stichting SAAF vulnerability disclosure policy. Its stated scope covers SAAF repositories without their own security policy. Use its private reporting route for weaknesses; never post secret values or real audit evidence in a public issue. |
| [Standard proposal form](.github/PULL_REQUEST_TEMPLATE/standard-proposal.md) | A short proposal for changing, adding or combining standards, with evidence, a check and the cost for maintainers. Its workshop/session references remain part of the existing form. A proposal is not an adopted standard. |
| [`AUDIT-CRITERIA.md`](AUDIT-CRITERIA.md) | Review criteria for these shared files. |

The nine standards themselves are maintained in the
[main repository's quality standards](https://github.com/SAAF-Project/SAAF-Project/blob/main/docs/conventions/quality-standards.md).
Their reference implementation belongs in the
[agent template](https://github.com/SAAF-Project/agent-template).
This repository links to those sources instead of maintaining another copy.

## Contributing across SAAF

For an improvement to an agent, tool or document, start with the repository
that maintains it. Follow the contribution instructions in that repository's
README and link the existing issue or pull request if one already covers the
work. Use the proposal form above for changes to a SAAF standard. Use the
private reporting route in SECURITY.md for a suspected vulnerability.

## Maintaining these files

Describe the concrete problem and source evidence in a pull request. For changes
to a standard, use the existing proposal form and preserve the distinction between
current rules and proposed improvements. Changes to reporting promises, contact
routes, scope or responsibilities need review by the responsible SAAF maintainers;
editing an index does not establish a new policy or assign a new owner.

Review local links and read the changed text before publication. Metadata or file
presence alone does not prove that a reporting channel works, a repository inherits
the intended file, or a maintainer has accepted responsibility. Repository-specific
behavior and private vulnerability details belong with their appropriate owners,
not in a public organization-wide inventory.

## Evidence and remaining limits

`AUDIT-CRITERIA.md` records review criteria for these shared files. The Community
documentation workflow checks each distinct document destination declared in the
first column of the opening Published documents table. Each destination must be
a tracked local file. Use a label containing a letter or number, keep the
introduction in plain prose, and leave a blank line after the table. External links
elsewhere in the README are reviewed separately.
Run the same check locally with
`python3 scripts/check_community_links.py`. Reviewers still confirm the meaning
of changes. Actual inheritance, mailbox operation, response times, accepted
ownership and the effect of future policy changes require separate verification.
The community guidance follows the commitments in the linked security policy.

## License

The [MIT License](LICENSE) applies only to the original community index (this
README), `AUDIT-CRITERIA.md`, and the repository's link checker, tests and CI
workflow. Reuse of the existing Stichting SAAF `SECURITY.md` and
`.github/PULL_REQUEST_TEMPLATE/standard-proposal.md` is governed by each
file's applicable terms. Linked repositories and other third-party material
follow their own licenses. For new SAAF
repositories intended for open-source release, use the [agent template][mit-template]
and confirm the copyright holder and contribution scope before publishing.
Each repository carries its own license.

[mit-template]: https://github.com/SAAF-Project/agent-template
