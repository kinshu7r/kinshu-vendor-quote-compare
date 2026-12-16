---
name: kinshu-vendor-quote-compare
description: "Normalize competing production quotes and flag scope gaps. Use for purchasing short-form edits, thumbnails, shoots or campaign production."
---

# Vendor Quote Compare

1. Extract each vendor's line items, included quantities and fees. Compare estimates in one currency. Preserve disagreement about usage rights, revisions, or scheduling as narrative notes.
2. Use identical deliverable IDs across offers. Run `python3 scripts/run.py input.json` with the structure in example.json.
3. Present complete quotes first and label any extra scope that affects price. Ask incomplete vendors about the specific missing quantities. Keep unquoted charges and unresolved scope assumptions explicit.
4. Produce a comparison and clarification questions. Leave vendor selection and outreach to the user.
