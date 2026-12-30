"""Confirmed variant links (docs/phono/variant_groups.md). Standard library only.

  etymon_ids_for_record   steps 1 and 2 of the rule for ONE record: the distinct etymon IDs
                          linked to that record (ticket #94)
Classifying a record, forming groups and deciding what is confirmed are not done here."""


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
