# Community-file review criteria

Scope: the organization documentation in this repository. These are review
criteria for existing files, not a new organization standard or an agent mandate.

| ID | Criterion | Evidence / limit |
|---|---|---|
| ORG-DOC-01 `[review]` | Readers can find the existing vulnerability disclosure policy and standard proposal form from one index. | README links resolve to tracked files. Link validation does not test private reporting or email delivery. |
| ORG-DOC-02 `[review]` | The index distinguishes the nine current standards, a proposed change and a reference template. | Text review and links to the maintained source; no separate normative copy. |
| ORG-DOC-03 `[review]` | An index update does not silently change disclosure commitments, contact information, standard rules or accepted roles. | Original `SECURITY.md` and proposal form are unchanged in the index PR. Future content changes require their own review. |
| ORG-DOC-04 `[review]` | Public organization guidance contains no new private repo assessment, customer input, secret value or vulnerability detail. | Review of the exact published diff, not a claim about all history or all organization repositories. |

Current validation covers navigation and editorial review only. No running agent,
CI, dependency installation, disclosure-channel probe, repository-inheritance test,
new license grant or owner acceptance is claimed. Unknown or unperformed checks
remain unassessed rather than receiving a green quality verdict.
