# Document Number Check

## Try it on your phone

**Would you reimburse these two school fair expenses?** This fictional example uses two receipts and a claim list. Both sets of numbers look right at first glance.

1. Tap **Copy** in the top right of the box below. If the icon is hidden, select the text and copy it.
2. Open a new chat in your AI app. Paste the whole example and send it.
3. Compare the answer with the original receipt numbers below. Your app can use the instructions in this box even if it cannot open links.

```text
Use Document Number Check.
Compare IDs as exact text. Keep leading zeros.
Receipts: 007 $35.00, 018 $12.50
Claims: 7 $35.00, 018 $12.50
Show both totals and the unmatched IDs.
Which original should I check and why?
Don't assume a duplicate or approve payment.
```

<details>
<summary><b>Check your answer</b></summary>

Each list totals <b>$47.50</b>. Receipt <code>018</code> matches. The $35 receipt says <code>007</code> while the claim says <code>7</code>. Check the number on the original $35 receipt and how the claim system records it before drawing a conclusion. A missing zero alone cannot establish a duplicate, fraud or payment.

</details>

**Use your own example.** Replace just the two lines starting with `Receipts` and `Claims` with anonymised references and amounts. Keep the IDs exactly as printed. Leave out names, addresses, account details and private files. Compare like currencies. Always verify against the originals.

This is the text-only exercise. It requires no coding or installation. It does not install a skill, run Python or submit a claim. For larger files, use the optional local checker below.

## Try the 501-row example

**Would you sign off two spending lists just because their totals match?** Try this fictional example on your phone. Check the last line in each column.

|   | Original | Export |
| --- | ---: | ---: |
| Data rows | 501 | 501 |
| Total | $5,035 | $5,035 |
| Last amount | $35 | $35 |
| Last reference | **`007`** | **`7`** |

The first 500 records are identical, each worth $10. The last references differ. The checker flags both and leaves them separate. Only the source records can tell you whether those codes refer to the same bill.

### Ask your AI assistant

Give a file-capable assistant [this skill folder](./) and ask it to try the public example first.

> Use document-number-check. Run the fictional demo if you have Python. Compare the references as text. Show me the differences even if both totals agree. What should I check in the original?

[Open the full instructions](SKILL.md) · [Try the revisions example](examples/revisions.csv) · [Download the collection](https://github.com/TomFairMind/everyday-agent-skills/archive/refs/heads/main.zip)

To install in an agent that supports folder-based skills, copy the entire `skills/document-number-check` folder into its skills directory. Keep your originals private. The optional script runs locally, reads files and prints JSON. It has no network calls or package dependencies. Your assistant may have its own data handling settings.

### Run it locally

From this folder with Python 3.9 or newer, run any of these commands. The demo builds both files in memory.

```sh
python3 scripts/check.py --demo
python3 scripts/check.py examples/revisions.csv
python3 scripts/check.py original.csv export.csv
```

The demo reports `source_only=["007"]`, `export_only=["7"]` and `status="review"`. In the revisions example, A, C, D and F total 25,550 cents. B conflicts, E is blank and the full total remains unresolved.

### Find the records to check

In the demo, open record 501 in each list. The `break_records` field points to `007` in the source and `7` in the export. For every difference it shows the latest contributing record numbers on **both** sides. An empty list means the ID is absent there. A disputed ID may be present on both sides, so check the raw values in `review` too.

Numbers start at 1 after the header. They count parsed CSV records, including repeated copies. Earlier revisions are excluded from the pointers. Embedded newlines can make editor line numbers differ. Neither pointer proves which version is correct.

### What the checker compares

- Use a normalized, comma-separated UTF-8 file. The header must be exactly `line_id,revision,amount_cents`. A UTF-8 BOM is accepted. Use one currency with two decimal places and one scope per comparison. Keep an unchanged copy of the original.
- Treat IDs as case-sensitive text. A leading zero is significant. Empty IDs, surrounding spaces, invalid revisions and malformed rows stop the check. Revisions are non-negative whole numbers. The highest revision wins only when your source actually uses that convention.
- For each ID at its highest revision, count identical copies once. Flag different raw readings, even `05` versus `5`. Accept signed integer cents such as `-250` or `0`. Blanks, plus signs, decimals and other unrecognized amounts require review. Locations in `readings` count data records starting at 1, excluding the header.
- `match` means the resolved ID, numeric revision and amount sets agree. Reordering rows, redundant copies and superseded history do not change that result. Changed pairs are shown as `[revision, amount_cents]`. An unresolved value in either list always gives `review`. A null total is unknown. Successful execution can still return `review`, so inspect the JSON.
- The script cannot read arbitrary spreadsheets, recover zeros already lost in both copies, determine if a bill is genuine, or establish that money moved. Use the [source inspection steps](SKILL.md) for scans and PDFs.

### Design references

The [pandas leading-zero report](https://github.com/pandas-dev/pandas/issues/73145) illustrates how type inference can change a code. [csv-diff](https://github.com/simonw/csv-diff) (Apache-2.0) shows key-based comparison. Here IDs stay as text and competing readings at the latest revision are retained before comparison. The script and fictional data were written for this example.

The [break-trace skill](https://github.com/anthropics/financial-services/blob/main/plugins/agent-plugins/gl-reconciler/skills/break-trace/SKILL.md) (Apache-2.0) helped shape the two-sided trace. This implementation reads only the supplied CSVs.
