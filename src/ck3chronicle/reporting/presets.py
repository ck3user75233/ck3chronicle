"""Named investigation definitions; no database, model loading or rendering."""
from .query import InvestigationQuery, QueryError, refinement_clauses

from .syntax import SYNTAX_CONDITIONS, syntax_selectors

PRESETS = {
    'hotspots': ('Script/file hotspots', 'Stored diagnostics with an identifiable script/file reference; rank occurrences and distinct exact records by emitter, referenced path and candidate association separately.'),
    'frequent': ('Frequent diagnostics', 'Exact diagnostic records ranked by selected-Run occurrence count within the effective scope.'),
    'syntax': ('Syntax-related diagnostics', 'OR of the nine explicit source-family and stored-message syntax selectors; both template and provisional records remain eligible.'),
    'new': ('Newly observed diagnostics', 'Positive exact identities absent from every successfully read included predecessor; newness is relative to this window.'),
    'symbol': ('Symbol/template investigation', 'An explicit template reference, template-text condition or typed binding selects exact diagnostics without merging identities.'),
}


def build_query(preset, value, *, limit=None, historical_limit=None, no_history=False):
    """Validate and compose inputs before requesting any stored Run metadata."""
    query = InvestigationQuery.from_dict(value or {}).to_dict()
    refinement = query['refinement']
    base = {'hotspots': {'has_source_reference': True},
            'new': {'newly_observed': True},
            'syntax': {'selectors': syntax_selectors()}}.get(preset)
    if base:
        refinement.setdefault('all', []).append(base)
    elif preset == 'symbol':
        fields = {'templates', 'template_text', 'template_exact', 'bindings'}
        if not any(fields & c.keys() or (
                c.get('selectors') and all(fields & b.keys() for b in c['selectors']))
                for c in refinement_clauses(refinement)):
            raise QueryError('symbol requires templates, template_text, template_exact or typed bindings in --query')
    elif preset not in (None, 'frequent'):
        raise QueryError(f'unknown preset: {preset}')
    if no_history:
        if query['analytics'].get('trailing_runs') is not None or any('newly_observed' in c for c in refinement_clauses(refinement)):
            raise QueryError('--no-history contradicts trailing_runs/newly_observed; remove the history-dependent option')
        query['analytics'] = {'history': False, 'include_absent': False}
    query['display']['limit'] = limit if limit is not None else query['display']['limit']
    query['display']['historical_limit'] = historical_limit if historical_limit is not None else query['display']['historical_limit']
    if query['display']['limit'] is None:
        query['display']['limit'] = 50
    if query['display']['historical_limit'] is None:
        query['display']['historical_limit'] = 20
    if not query['purpose']:
        query['purpose'] = PRESETS[preset][1] if preset else 'Custom stored diagnostic investigation'
    return InvestigationQuery.from_dict(query)


def preset_description(preset):
    result = {'name': preset or 'custom', 'title': PRESETS[preset][0] if preset else 'Custom investigation',
              'condition': PRESETS[preset][1] if preset else 'The explicit structured query supplies every condition.'}
    if preset == 'syntax':
        result.update(selectors=syntax_selectors(),
            evidence=[{'source_family': f, 'message_contains': t} for f, t in SYNTAX_CONDITIONS],
            exclusions='Excludes generic trigger errors, failed context switches and context-dependent named tokens. This is an explicit selection, not an exhaustive syntax taxonomy or causal inference.',
            research='docs/CK3_SYNTAX_DIAGNOSTICS_RESEARCH.md#concrete-selector-handoff')
    return result
