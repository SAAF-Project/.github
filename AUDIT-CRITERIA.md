# Community-file review criteria

Scope: the organization documentation in this repository. These are review
criteria for existing files, not a new organization standard or an agent mandate.

| ID | Criterion | Evidence / limit |
|---|---|---|
| ORG-DOC-01 `[review]` | Readers can find the existing vulnerability disclosure policy and standard proposal form from one index. | The Community documentation workflow checks the direct links to those tracked files and this criteria file in the opening Published documents table. Private reporting and email delivery require separate checks. |
| ORG-DOC-02 `[review]` | The index distinguishes the nine current standards, a proposed change and a reference template. | Text review and links to the maintained source; no separate normative copy. |
| ORG-DOC-03 `[review]` | An index update does not silently change disclosure commitments, contact information, standard rules or accepted roles. | Original `SECURITY.md` and proposal form are unchanged in the index PR. Future content changes require their own review. |
| ORG-DOC-04 `[review]` | Public organization guidance contains no new private repo assessment, customer input, secret value or vulnerability detail. | Review of the exact published diff, not a claim about all history or all organization repositories. |
| ORG-DOC-05 `[code]` | A caller's tracked README and audit criteria resolve their local destinations and anchors, with at least one successful link check. | [Documentation navigation workflow](.github/workflows/documentation-navigation.yml) uses a checksum-verified link checker, works offline and leaves external destinations and runtime behavior unassessed. |

Current validation covers the tracked local links and editorial review. Private
reporting, repository inheritance and owner acceptance require their own evidence.
Unknown or unperformed checks remain unassessed.
