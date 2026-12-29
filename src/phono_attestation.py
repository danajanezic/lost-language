"""Checks on one attestation record (docs/phono/attestation.md). Standard library only.

Only the combination of `source_rows_state` and `source_rows` is checked here (ticket #21).
Entry contents, scalar fields and provenance are not checked."""
from collections.abc import Mapping

_MATCHED = "matched"
_LOOKUP_EMPTY = "lookup_empty"
_TABLE_NOT_FETCHED = "table_not_fetched"


def source_rows_valid(record):
    """True if `record` holds one of the three allowed combinations:

    matched            a list with one entry or more, every entry a mapping
    lookup_empty       an empty list
    table_not_fetched  None

    Anything else gives False: a record that is not a mapping, a missing key, an unknown
    or non-string state, or a container that does not fit the state. Other fields are
    ignored. Nothing is changed and the order of the entries is not looked at."""
    if not isinstance(record, Mapping):
        return False
    if "source_rows_state" not in record or "source_rows" not in record:
        return False
    state = record["source_rows_state"]
    rows = record["source_rows"]
    if not isinstance(state, str):
        return False
    if state == _TABLE_NOT_FETCHED:
        return rows is None
    if state == _LOOKUP_EMPTY:
        return type(rows) is list and len(rows) == 0
    if state == _MATCHED:
        return type(rows) is list and len(rows) > 0 and all(isinstance(e, Mapping) for e in rows)
    return False
