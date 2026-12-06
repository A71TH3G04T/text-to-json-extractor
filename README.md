# Messy Text to JSON Extractor

Paste a messy sentence about a person and get clean, structured JSON back.

It uses Gemini's structured output: instead of asking nicely for JSON and hoping, the request includes a schema, and Gemini has to answer in exactly that shape.

## How it works

The request sets two things:

- `response_mime_type="application/json"`, so the answer is JSON and nothing else
- `response_schema=person_schema`, which says which fields exist and what type each one is

| Field | Type | Required |
| --- | --- | --- |
| `name` | string | yes |
| `city` | string | yes |
| `skills` | list of strings | yes |
| `age` | integer | no |
| `years_experience` | integer | no |
| `email` | string | no |

Optional fields are simply left out when the text doesn't mention them, so incomplete input still gives valid JSON. The answer is parsed with `json.loads` and printed with indentation.

## Run it yourself

```
pip install -r requirements.txt
```

Put your Gemini API key in a file called `.env` next to `extract.py`:

```
GEMINI_API_KEY=your_key_here
```

Then:

```
python extract.py
```

Paste something like:

```
hey im sara, 24, based in lahore. i do python and sql, been coding about 3 yrs. mail me at sara@example.com
```

Type `exit` to quit.

## Why this is useful

The same pattern works for anything with a known shape: invoices, job posts, product listings, support tickets. Free text goes in, and data your code can rely on comes out.

## Built with

Python, the Gemini API (`google-genai`, structured output) and `python-dotenv`.
