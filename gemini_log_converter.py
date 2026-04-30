import json
import re

def sanitize_key(key):
    """Sanitizes JSON keys to be compatible with BigQuery column names."""
    return re.sub(r'[^a-zA-Z0-9_]', '_', key)

def sanitize_dict(d):
    """Recursively sanitizes keys in a dictionary."""
    if not isinstance(d, dict):
        return d
    new_dict = {}
    for k, v in d.items():
        new_key = sanitize_key(k)
        if isinstance(v, dict):
            new_dict[new_key] = sanitize_dict(v)
        elif isinstance(v, list):
            new_dict[new_key] = [sanitize_dict(item) if isinstance(item, dict) else item for item in v]
        else:
            new_dict[new_key] = v
    return new_dict

def remove_empty_dicts(obj):
    """Recursively removes empty dictionaries to avoid BigQuery unsupported empty struct errors."""
    if not isinstance(obj, dict):
        if isinstance(obj, list):
            return [remove_empty_dicts(item) for item in obj]
        return obj
    new_dict = {}
    for k, v in obj.items():
        processed_v = remove_empty_dicts(v)
        if processed_v == {}:
            continue
        new_dict[k] = processed_v
    return new_dict

def process_log_entry(entry):
    """Processes a single log entry to ensure schema consistency."""
    entry = sanitize_dict(entry)
    proto_payload = entry.get('protoPayload', {})
    
    if 'protoPayload' in entry:
        # Normalize status field to always be a struct with code and message
        status = proto_payload.get('status')
        normalized_status = {"code": 0, "message": ""}
        
        if isinstance(status, dict):
            normalized_status["code"] = status.get("code", 0)
            normalized_status["message"] = status.get("message", "")
        elif status is not None and status != "":
            normalized_status["message"] = str(status)
            normalized_status["code"] = -1
            
        proto_payload['status'] = normalized_status
        
        # Normalize engine field to always be a struct
        request = proto_payload.get('request', {})
        if isinstance(request, dict):
            engine = request.get('engine')
            if isinstance(engine, str):
                request['engine'] = {'name': engine}
                
    entry = remove_empty_dicts(entry)
    return entry

def convert_json_to_bq_jsonl(input_json_path, output_jsonl_path):
    print(f"Starting conversion: {input_json_path}")
    with open(input_json_path, 'r', encoding='utf-8') as f:
        logs = json.load(f)
    print(f"Processing {len(logs)} log entries...")
    with open(output_jsonl_path, 'w', encoding='utf-8') as f:
        for entry in logs:
            processed_entry = process_log_entry(entry)
            f.write(json.dumps(processed_entry, ensure_ascii=False) + '\n')
    print(f"Conversion completed! Saved to: {output_jsonl_path}")

if __name__ == '__main__':
    # Replace with your actual file paths
    INPUT_FILE = 'audit_logs.json'
    OUTPUT_FILE = 'audit_logs_prepared.jsonl'
    
    # Example usage:
    # convert_json_to_bq_jsonl(INPUT_FILE, OUTPUT_FILE)
    print("Please update INPUT_FILE and OUTPUT_FILE paths and uncomment the function call to run.")
