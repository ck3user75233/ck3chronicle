"""Explicit syntax selections over stored messages, independent of model IDs.

These are report selections, not a classifier or an exhaustive syntax taxonomy.
The triage inventory includes the later owner-requested token/lexer cases.
"""
ASSIGNMENT_REASON = "Trigger is simple assign, but used a symbol other than '=' in the middle"
SYNTAX_CONDITIONS = (
    ('pdx_persistent_reader.cpp', 'Unexpected token: =,'),
    ('pdx_persistent_reader.cpp', 'Malformed token: {,'),
    ('jomini_script_system.cpp', ASSIGNMENT_REASON),
    ('localization_reader.cpp', "Unexpected localization token 's'"),
    ('localization_reader.cpp', "Unexpected localization token ','"),
    ('localization_reader.cpp', 'Missing quoted string value for key'),
    ('pdx_data_localize.cpp', "Unterminated '$'"),
    ('pdx_data_localize.cpp', 'is missing required quote-escaping'),
    ('pdx_data_statementparser.cpp', 'Unexpected characters found at end of Statement'),
)
TRIAGE_CONDITIONS = (
    ('pdx_persistent_reader.cpp', 'Unexpected token:'),
    ('pdx_persistent_reader.cpp', 'Unexpected equals token:'),
    ('pdx_persistent_reader.cpp', 'Failed to read key reference: : ,'),
    ('lexer.cpp', 'expected { after'),
    ('pdx_persistent_reader.cpp', 'expected { after'),
    ('lexer.cpp', 'Backslash followed by neither quote nor backslash'),
    ('pdx_persistent_reader.cpp', 'Invalid date string due to:'),
)


def syntax_selectors(*, triage=False):
    conditions = SYNTAX_CONDITIONS + (TRIAGE_CONDITIONS if triage else ())
    return [{'source_families': [family], 'message': {'contains': text}}
            for family, text in conditions]


def syntax_query(*, triage=False):
    return {'scope': {}, 'refinement': {'selectors': syntax_selectors(triage=triage)},
            'analytics': {'history': False, 'include_absent': False},
            'purpose': 'Explicit source-family and stored-message syntax conditions.'}


def native_syntax(family, message):
    return any(family == source and text.casefold() in message.casefold()
               for source, text in SYNTAX_CONDITIONS + TRIAGE_CONDITIONS)
