# Gemini Audit Log to BigQuery Converter

This project provides a Python script to process and sanitize Gemini audit logs (exported as JSON) and convert them into JSONL format suitable for direct ingestion into Google BigQuery.

## Features

- **Schema Consistency**: Ensures that fields like `protoPayload.status` and `protoPayload.request.engine` have a consistent structure (JSON object/RECORD) across all log entries, preventing BigQuery ingestion failures due to schema drift.
- **Key Sanitization**: Recursively sanitizes JSON keys to comply with BigQuery column naming rules (only alphanumeric characters and underscores).
- **Empty Struct Removal**: Recursively removes empty dictionaries (`{}`) to avoid BigQuery "Unsupported empty struct type" errors.
- **Hierarchy Preservation**: Maintains the full nested structure of the audit logs, allowing for complex analysis using BigQuery's native JSON or RECORD query capabilities.

## Prerequisites

- Python 3.x

## Usage

1.  Place your exported Gemini audit logs JSON file in the same directory or specify its path.
2.  Update the `INPUT_FILE` and `OUTPUT_FILE` paths in `gemini_log_converter.py`.
3.  Uncomment the call to `convert_json_to_bq_jsonl` in the `__main__` section.
4.  Run the script:

    ```bash
    python3 gemini_log_converter.py
    ```

## Configuration

In `gemini_log_converter.py`:

```python
if __name__ == '__main__':
    INPUT_FILE = 'your_input_file.json'
    OUTPUT_FILE = 'your_output_file.jsonl'
```

## Contributing

Feel free to open issues or submit pull requests for improvements.
