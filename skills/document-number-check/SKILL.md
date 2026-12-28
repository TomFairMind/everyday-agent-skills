---
name: document-number-check
description: Verify amounts extracted from invoices, receipts, and document tables when digits or signs may be clipped, assigned to the wrong cell, repeated by overprinting, or counted twice. Compare two normalized CSVs by exact ID and latest revision to catch mismatched references, missing leading zeros, conflicting amounts and blanks even when totals agree.
---

# Document number check

For a CSV comparison, keep references as text and ask which revision rule applies. With the exact header `line_id,revision,amount_cents`, one currency and an agreed highest-revision rule, follow the [local checker guide](README.md). Use `python3 scripts/check.py --demo` here for a fictional example. Keep original-only and export-only references separate, even if they look alike. Use `break_records` to locate the latest contributing records on both sides before proposing a correction. Count data records from 1 after the header. A match between totals cannot settle identity. If the input contract differs, identify the missing mapping before converting a copy. Never overwrite the source.

1. **Locate the amount in the original.** Record the document version, page, row identifier or location, and column. Retain the raw extracted string. Check the row label and column heading before assigning a number to a transaction. Keep the sign, decimal separator, and currency as shown until their meaning is clear.
2. **Inspect the whole cell and its neighbors.** If a digit or sign touches an edge, inspect a wider area of the original. Keep enough of the adjacent cells to distinguish separate values. A wider read can recover clipped characters or pull in another column. Two reads that share a clipped region can agree and still omit the same characters. Keep ambiguous assignments separate and mark the affected field for review.
3. **Check apparent duplicate digits at their source positions.** Identical glyphs nearly on top of one another can be an extraction artifact. Side-by-side digits are part of the amount. Different digits at the same position are a conflict. Use a deduplicated reading as a candidate and require independent evidence before confirming it.
4. **Verify the value and the transaction separately.** Use a legible full amount on the original, a supplied line-level reference, or a clearly applicable check such as quantity times rate with known units and rounding. A second extraction of the same clipped region and a matching grand total cannot confirm a disputed line. Keep equal amounts on distinct transactions. Exclude a repeat only when source identity and row evidence show that it is the same record.
5. **Report evidence without changing source values.** Show the location, raw reading, supported value if any, and the reason for uncertainty. Mark an unresolved cell **TBC (needs review)** and retain other verified cells. If an unresolved amount affects a total, label that total TBC. A verified subtotal may still be shown with its scope. Leave records unchanged.

## Synthetic checks

| Source evidence | Extracted reading | Expected result |
| --- | --- | --- |
| The full original clearly shows `12,450.00` | Two reads of a narrow crop show `2,450.00` | Report the missing first digit and cite the full original. |
| An item code `28` and amount `640` occupy neighboring cells | `28640` appears in the amount column | Flag the merge and keep the two fields distinct. Confirm the amount only if its cell is clear. |
| A clear original shows `700`. The last zero appears twice at one position in the text layer, while the two real zeros are side by side | `7000` | Report `700` as verified against the original. |
| Two different digits overlap at the same position. The only other evidence is a printed grand total | The extracted number looks plausible | Leave the amount and its dependent computed total TBC. |
| Line IDs `P7` and `P8` each show `35.00` for two separate transactions | A deduplication step keeps one row | Retain both and reconcile to `70.00`. |

## Try it with a file

Open [revisions.csv](examples/revisions.csv). The amounts are integer cents. For each line ID, keep the highest revision and count identical copies once. If the latest revision has conflicting amounts or a blank, flag that ID for review. Keep credits and explicit zeroes. Return the confirmed IDs, the subtotal in cents, the IDs needing review and the status of the complete total. Check which two different lines have the same value.
