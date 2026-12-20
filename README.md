# Vendor Quote Compare

Compare production quotes against the same deliverable list and reveal why a cheaper quote may be incomplete.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Provide a `currency` label, a `required` object mapping deliverable IDs to quantities, and `quotes`. Each quote has `vendor`, `currency`, `fees_minor` and `items` with `id`, `quantity` and `unit_minor`. Totals include extra items and fees. A quote with missing units is marked incomplete and never ranked. Currency conversion and unquoted taxes are outside the model. Enter fees and applicable taxes in fees_minor if included.

## Use in Claude

Upload the individual skill ZIP in Claude under Customize → Skills. Enable the skill and ask it to perform the workflow described in SKILL.md. Running the bundled script requires a Claude environment with code execution.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "currency": "USD",
  "quotes": [
    {
      "vendor": "Studio A",
      "total_minor": 22900,
      "missing": {}
    },
    {
      "vendor": "Studio B",
      "total_minor": 10000,
      "missing": {
        "reel": 1,
        "thumbnail": 2
      }
    }
  ],
  "ranked_complete": [
    "Studio A"
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
