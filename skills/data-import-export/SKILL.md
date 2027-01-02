---
name: data-import-export
description: "Builds reliable CSV, spreadsheet, and other file imports and exports, with clear errors for each row and values that survive the trip. Use when adding a bulk upload or download of records, when an import fails partway, duplicates rows, or rejects them without saying why, when exported IDs lose leading zeros or text is garbled, or when the user asks to 'import this spreadsheet' or 'export to CSV'."
---

# Data Import and Export

## Goal
Exchange records through files without changing their values, tell people exactly which rows failed and why, and let them try again without creating duplicates.

## Why
Files come from tools that guess at types, encodings and dates, so wrong values often load without an error. A vague 'import failed' leaves people unable to tell what was saved, and an export can leak fields or run as a formula on someone else's computer.

## Import and Export Patterns

| Rule | What to do and why |
|---|---|
| Write down the file contract | State the encoding, delimiter, required and optional headers, types, date format, time zone and limits, and provide a sample file. Reject a missing or repeated header before reading any row, and report unknown ones. |
| Use a strict, real parser | Quoted fields can contain delimiters, quotes and newlines, so never split on commas or lines. Many parsers accept an unclosed quote and swallow the rows after it, so turn on strict mode, or treat a quote still open at the end as an error, and test it. Accept a byte order mark. Reject an unexpected encoding instead of replacing characters. |
| Keep identifiers as text | Postal codes, phone numbers and account numbers lose leading zeros or digits when read as numbers. Check that the library isn't guessing types. |
| Refuse ambiguous values | Don't guess whether 03/04 is March or April. Accept the contract's format, or have the person choose one for the whole file. |
| Define what empty means | Separate a missing column, an empty cell and a zero. For updates, say whether an empty cell clears the value or leaves it alone. |
| Choose whole-file or partial acceptance | Use whole-file when rows depend on each other, and save nothing if any row fails. Use partial when rows stand alone, and say which were saved. Agree on it with the user, and show it before the import starts. |
| Report every bad row | Give the row number as a spreadsheet shows it (quoted newlines make line numbers differ), the column, the problem and how to fix it. Continue past a bad row, up to a limit, unless broken quoting hides where rows end. Offer the failed rows as a file that can be corrected and imported again. |
| Make repeats safe | Match duplicates on a business key backed by a unique constraint, within the file and against saved records, and say whether a match is skipped, updated or rejected. Give each import an ID and save its progress with its rows, so a crash resumes and the same file uploaded again creates nothing new. With no business key, record the import ID and row number, and warn when a file's contents were already imported. |
| Bound the work | Read and write in a stream or in batches. Limit file size, rows, columns and field length, and the unpacked size of compressed formats, including spreadsheets. Move long runs out of the request and show progress. |
| Export only what the person may see | Apply the same record and field permissions as the screens, on the server, with an explicit list of columns. Check access again at download, and expire stored files. |
| Make exports complete and consistent | Use a stable order and a consistent view of the data. Publish the file only once it is finished, with its row count. |
| Neutralize formulas in spreadsheet exports | For files people open in a spreadsheet, prefix text that starts with `=`, `+`, `-`, `@`, a tab or a line break. Leave real numbers and exports meant for programs alone, and document the change. Leave a phone value made only of digits, spaces and an optional leading `+` alone too, since a prefix would corrupt it, and check each value, not just the column name. Where people need exact values or will edit the file, offer a spreadsheet format with text columns instead, because a CSV opened in a spreadsheet also loses leading zeros. |

Example in Python, for the text columns of a CSV opened in a spreadsheet:

```python
RISKY = ("=", "+", "-", "@", "\t", "\r", "\n")

def spreadsheet_text(value):
    # The CSV writer must still quote the field. Don't use this on numeric columns.
    return "'" + value if value.startswith(RISKY) else value
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "It's only a CSV, so split on commas." | The first address with a comma or a newline shifts every column after it. |
| "They can fix the file and upload it again." | Without duplicate handling, every row that worked is now there twice. |
| "It opened fine in my spreadsheet." | The spreadsheet may already have changed the IDs and dates before you saw them. |

## Red Flags
- Parsing by splitting strings, or a whole file loaded into memory with no size limit.
- An error that says the import failed without naming a row, or rows skipped without a report.
- An ID column read as a number, or a date parsed by guessing its format.
- An export that writes every column of a record, or untrusted text with no formula handling.
