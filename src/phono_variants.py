"""Confirmed variant links (docs/phono/variant_groups.md). Standard library only.

  etymon_ids_for_record   steps 1 and 2 of the rule for ONE record: the distinct etymon IDs
                          linked to that record (ticket #94)
  record_state            step 3 for ONE record: its state from that set (ticket #97)
Forming groups and deciding what is confirmed are not done here."""


def etymon_ids_for_record(record_id, links):
    """The set E(r) of docs/phono/variant_groups.md for one record: a frozenset of the distinct
    etymon IDs among the `(record_id, etymon_id)` pairs of `links` whose record ID equals
    `record_id` exactly. Empty if no pair names the record.

    `links` is any iterable of already-confirmed pairs of strings and is read once, in one
    pass. A pair listed several times counts once (step 1), and two or more different etymon
    IDs on the record are all kept (the record is then conflicting; saying so is not this
    function's job). IDs are opaque: they are compared for equality only and are not trimmed,
    case-folded, parsed or otherwise changed. Pairs naming other records are ignored. Inputs
    are assumed well formed; nothing is validated, classified or grouped, `links` is not
    modified, and no file is read."""
    return frozenset(etymon_id for linked_record, etymon_id in links if linked_record == record_id)


def record_state(etymon_ids):
    """Step 3 of docs/phono/variant_groups.md for one record. Given the frozenset of distinct
    etymon IDs that `etymon_ids_for_record` returns, give exactly one of three strings:

    "unassigned"    the set is empty
    "resolved"      the set holds exactly one etymon ID
    "conflicting"   the set holds two or more different etymon IDs

    Only the number of IDs is used. No ID is chosen, read, compared or changed, so the labels
    stay opaque. The input is assumed well formed and is not modified. Raw links are not
    consumed here, no record is grouped with another, and no file is read."""
    count = len(etymon_ids)
    if count == 0:
        return "unassigned"
    if count == 1:
        return "resolved"
    return "conflicting"
