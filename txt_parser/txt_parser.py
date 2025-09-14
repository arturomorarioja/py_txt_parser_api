import os
from flask import Blueprint, jsonify, request, abort

bp_txt_parser = Blueprint('txt_parser', __name__)

# Defaults for the flat TXT format
FIELD_DELIM = '|'
RECORD_DELIM = '~'
EOF_MARKER = '#EOF#'

@bp_txt_parser.route('/parse/<path:file_name>', methods=['GET'])
def parse_txt(file_name: str):
    # Column names from repeated ?col=... params
    cols = [c.strip() for c in request.args.getlist('col') if c and c.strip()]

    if not file_name:
        abort(400, description='Missing file path.')

    # Resolve path relative to current working directory
    abs_path = os.path.abspath(file_name)

    # Read file
    try:
        with open(abs_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        abort(404, description=f'File not found: {abs_path}')
    except UnicodeDecodeError:
        abort(400, description='Unsupported encoding. Expected UTF-8.')

    if not content:
        return jsonify([])

    # Remove newlines
    content = content.replace('\r', '').replace('\n', '')

    # Trim EOF marker if present
    eof_pos = content.find(EOF_MARKER)
    if eof_pos != -1:
        content = content[:eof_pos]

    content = content.strip()
    if not content:
        return jsonify([])

    # Split records and fields
    raw_records = [r for r in content.split(RECORD_DELIM) if r != '']
    first_fields = raw_records[0].split(FIELD_DELIM)
    field_count = len(first_fields)

    # Use provided col names or synthesize
    header = cols if cols else [f'field{i}' for i in range(1, field_count + 1)]

    if cols and len(cols) != field_count:
        abort(400, description=f'Provided columns ({len(cols)}) do not match field count ({field_count}).')

    data = []
    for idx, rec in enumerate(raw_records, start=1):
        parts = [p.strip() for p in rec.split(FIELD_DELIM)]
        if len(parts) != field_count:
            abort(400, description=f'Record {idx} has {len(parts)} fields, expected {field_count}.')
        data.append(dict(zip(header, parts)))

    return jsonify(data)