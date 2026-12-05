# SAAF organization community files

This documentation repository publishes shared community guidance for the
SAAF-Project GitHub organization and the checks used to maintain those documents.

## Published documents

| File | Purpose |
|---|---|
| [`SECURITY.md`](SECURITY.md) | The existing Stichting SAAF vulnerability disclosure policy. Its stated scope covers SAAF repositories without their own security policy. Use its private reporting route for weaknesses; never post secret values or real audit evidence in a public issue. |
| [Standard proposal form](.github/PULL_REQUEST_TEMPLATE/standard-proposal.md) | A short proposal for changing, adding or combining standards, with evidence, a check and the cost for maintainers. Its workshop/session references remain part of the existing form. A proposal is not an adopted standard. |
| [`AUDIT-CRITERIA.md`](AUDIT-CRITERIA.md) | Review criteria for these shared files. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Shared contribution guidance, including repository-specific licences and contribution rights. |

## Contributing across SAAF

1. **Improve an agent, tool or document.** Open the repository that maintains it,
   follow its contribution instructions and link an existing issue or pull request
   if it already covers the work.
2. **Propose a standards change.** Copy the headings from the public
   [standard proposal form](.github/PULL_REQUEST_TEMPLATE/standard-proposal.md)
   into the relevant pull request. If you lack access to the standards repository,
   start in the [public issue tracker](https://github.com/SAAF-Project/.github/issues)
   for this community repository. Include a publishable example, a way to check
   the change and its cost for maintainers.
3. **Report a suspected vulnerability.** Follow the private reporting route in
   [SECURITY.md](SECURITY.md).

### References for members with repository access

The [nine quality standards][quality-standards] are maintained in the main
repository. Their reference implementation is in the [agent template][mit-template].
Both destinations require GitHub access to the corresponding SAAF repository.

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

### Reusable documentation navigation check

The [Documentation navigation workflow](.github/workflows/documentation-navigation.yml)
checks the tracked `README.md` and `AUDIT-CRITERIA.md` in the calling repository.
Require at least one resolved local link. The job checks relative file links,
images and local anchors offline. External URLs are outside this check, as are
implementation maturity and rights to reuse documents. Call the workflow by its
full commit SHA from a normal pull-request or default-branch push workflow, with
read-only `contents` permission and no inherited secrets. The runner downloads
and verifies a pinned Lychee release before checking links.

AI assisted this documentation check in preparation for the SAAF symposium on
8 December 2026. Thank you to the contributors who established the existing
community link checks and review guidance.

## License

The [MIT License](LICENSE) applies only to the original community index (this
README), `AUDIT-CRITERIA.md`, the shared `CONTRIBUTING.md`, and the repository's link checker, tests and CI
workflows, including the reusable documentation navigation workflow. Reuse of the existing Stichting SAAF `SECURITY.md` and
`.github/PULL_REQUEST_TEMPLATE/standard-proposal.md` is governed by each
file's applicable terms. Linked repositories and other third-party material
follow their own licenses. For a new SAAF repository intended for open-source
release, confirm the copyright holder and contribution scope before publishing.
The [agent template][mit-template] is the starting point for members with access.
Record each repository’s applicable terms in its own license file.

[quality-standards]: https://github.com/SAAF-Project/SAAF-Project/blob/main/docs/conventions/quality-standards.md
[mit-template]: https://github.com/SAAF-Project/agent-template
