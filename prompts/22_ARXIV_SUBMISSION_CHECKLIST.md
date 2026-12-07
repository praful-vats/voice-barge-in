# 22 · arXiv submission candidate checklist

**Assigned role** — Release editor and submission package maintainer.

**Objective** — Build a self-contained source bundle and verify current arXiv technical and authorship requirements.

## Prerequisites and required inputs

Read `paper/main.tex`, claim index, final PDF, independent/reviewer status, `dist/reproducibility_report.md`, artifact/data register and current author decisions.

**Dependencies** — Network for fresh policy verification, compatible TeX engine, archive inventory/checksum utility and clean extraction/build environment.

## Implementation instructions

On the intended packaging date, open official arXiv pages; log URLs, dates, actual requirements and applicability for category, cross-list, endorsement/account eligibility where relevant, license choices, author metadata, AI use, source packaging, file limits, accepted TeX engine/packages, .bbl handling, ancillary material and rights. Begin with the [submission overview](https://info.arxiv.org/help/submit/index.html) and [TeX submission guide](https://info.arxiv.org/help/submit_tex.html); follow current official links. Record policy uncertainty for author review. Do not encode remembered limits or assume category acceptance.

- [ ] Reassess cs.DC, cs.SD, eess.AS and cs.NI against the contribution that survived review. Provide one primary recommendation and justified optional cross-lists.
- [ ] Confirm title, abstract, names/order, affiliations, disclosures, funding and conflicts with the author; leave unknown entries open.
- [ ] Verify rights for source, tools, speech data, figures and small ancillary material. Exclude restricted material, credentials, raw participant audio and internal logs from the submission bundle.
- [ ] Build from an allowlist of necessary .tex, bibliography/bibliography output as required, classes/styles and figures. Preserve relative paths/case, remove host-specific references and inspect archive bytes. Use a separate reproducibility/artifact bundle for allowed materials outside manuscript-source scope.
- [ ] Unpack to a clean directory, run an arXiv-compatible build and inspect compiled PDF against the reviewed candidate. Record engine, exit, warnings, unresolved refs and checksum. Map every included generated result back to the frozen artifact index.
- [ ] Prepare metadata, abstract, category rationale, license decision fields, source archive, predicted issues and exact human review steps. Keep actual final submission pending explicit author approval.

## Expected outputs

`docs/ARXIV_SUBMISSION_CHECKLIST.md`, `dist/arxiv-source.tar.gz`, `dist/submission_metadata.md`, `dist/submission_manifest.json`, clean-build receipt and reviewed PDF.

## Acceptance criteria

Every applicable item is verified with a current official source or remains explicitly blocked. Archive compiles in a clean environment, resolves all references and has a checked manifest. Distinguish technical packaging, author approval and actual submission status.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py paper --final
python scripts/package_arxiv.py --verify-clean
python scripts/verify_stage.py submission
```

## Failure handling and prohibited shortcuts

If offline, create a dated manual verification checklist and withhold the submission-ready label. If the author must choose a license or account action, provide exact options and effects. Do not impersonate authors, invent endorsement, transmit the paper, register accounts or state arXiv acceptance.

## Proceed when

Give the validated candidate and outstanding decisions to 23.
