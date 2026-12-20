# Subhasitas

A collection of quotes (Sanskrit: सुभाषित, subhāṣita) as JSON files, with a helper script to combine and filter them. Apps that show the quotes live in their own repos.

## Layout

- The folder under `quotes/` is the category, for example `software` or `life/hindu/subhashitas`.
- Each file holds the quotes from one source. `source`, `source_url` and `author` are stated once at the top.
- Tags are themes that cut across categories.

```json
{
  "source": "Name of the book, talk or person",
  "source_url": "https://...",
  "author": "...",
  "quotes": [
    {"id": "unique-id-001", "text": {"en": "..."}, "ref": "Tip 1", "tags": ["learning"]}
  ]
}
```

`id`, `text` and `source` are required. A quote can have a `note`, for example when the wording is tidied or second-hand, and its own `author` when that differs from the file's. Ids are unique across the repo and never change. `text` is keyed by language code: `en`, `kn`, `sa`, `sa-Latn` (transliteration).

## Getting quotes

Needs Python 3 only.

```
scripts/quotes.py                             # everything, as one JSON document
scripts/quotes.py -c life                     # a category and everything below it
scripts/quotes.py -t humility -t learning     # quotes with any of these tags
scripts/quotes.py -c software -r -f text      # one random quote, as plain text
```
