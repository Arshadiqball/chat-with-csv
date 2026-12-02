# Chat with CSV

Chat with a CSV file. Ask for a total or a filter and see the rows that produced the number.

People look this up as `chat with csv github` when they want source code they can run, read, and change.

## Features

- Load rows from a headered CSV string.
- Sum a numeric column, optionally where another column matches.
- The result includes the matching rows.
- Unknown columns are rejected.

## Quick start

```bash
python chat_with_csv.py
python test_chat_with_csv.py
```

## Example

```python
from chat_with_csv import CsvChat
chat = CsvChat()
chat.load("region,amount\nEU,10\nUS,5\n")
print(chat.sum_where("amount", "region", "EU"))
```

## How it fits together

load() reads RFC-style CSV. sum_where() is the calculation the chat shows under the answer, so the number is checkable.

## Limits

Questions are structured: a metric column, and an optional column=value filter. It will not guess a chart type.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
