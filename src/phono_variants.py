"""Confirmed variant links (docs/phono/variant_groups.md). Standard library only.

  etymon_ids_for_record   steps 1 and 2 of the rule for ONE record: the distinct etymon IDs
                          linked to that record (ticket #94)
  record_state            step 3 for ONE record: its state from that set (ticket #97)
  members_of_etymon       step 4 for ONE etymon: the records resolved to it alone (ticket #99)
  confirmed_groups        step 4 for ALL etyma: every nonempty confirmed group (ticket #101)
  pending_record_ids      step 3, the other side: the records pending review (ticket #104)
Forming all groups at once and deciding what is confirmed are not done here."""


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


def members_of_etymon(etymon_id, etymon_ids_by_record):
    """Step 4 of docs/phono/variant_groups.md for one etymon. `etymon_ids_by_record` maps each
    distinct record ID to the frozenset of confirmed etymon IDs that `etymon_ids_for_record`
    gives for it. Returns a frozenset of the record IDs whose state (`record_state`) is
    "resolved" and whose single etymon ID equals `etymon_id` exactly.

    Unassigned records (empty set) and conflicting records (two or more IDs) are never members,
    also when a conflicting record's set contains `etymon_id`. A group of one record is
    returned as it is; if no record matches, the result is the empty frozenset. IDs are opaque:
    compared for equality only, never trimmed, case-folded, parsed or changed. The order of the
    mapping does not matter. Inputs are assumed well formed and are not modified; raw links are
    not consumed, groups of other etymons are not built, and no file is read."""
    return frozenset(
        record_id
        for record_id, etymon_ids in etymon_ids_by_record.items()
        if record_state(etymon_ids) == "resolved" and etymon_id in etymon_ids
    )


def confirmed_groups(etymon_ids_by_record):
    """Step 4 of docs/phono/variant_groups.md for every etymon at once. `etymon_ids_by_record`
    is the mapping that `members_of_etymon` takes: each distinct record ID to the frozenset of
    its confirmed etymon IDs. Returns a new dict from each etymon ID that has at least one
    resolved record to the frozenset of the record IDs resolved to it (`members_of_etymon`).

    Only resolved records (`record_state`) are placed, each in exactly one group, so the groups
    are disjoint. Unassigned and conflicting records are in no group, and an etymon that only
    conflicting records name gets no entry: no group is ever empty. A group of one record is
    kept. IDs are opaque: compared for equality only, never trimmed, case-folded, parsed or
    changed. The order of the mapping does not matter. Inputs are assumed well formed and are
    not modified; raw links are not consumed, no pending list is built, nothing is scored and
    no file is read."""
    resolved_etyma = {
        etymon_id
        for etymon_ids in etymon_ids_by_record.values()
        if record_state(etymon_ids) == "resolved"
        for etymon_id in etymon_ids
    }
    return {
        etymon_id: members_of_etymon(etymon_id, etymon_ids_by_record)
        for etymon_id in resolved_etyma
    }


def pending_record_ids(etymon_ids_by_record):
    """The records that step 3 of docs/phono/variant_groups.md sends to the pending list.
    `etymon_ids_by_record` is the mapping that `confirmed_groups` takes: each distinct record
    ID to the frozenset of its confirmed etymon IDs. Returns a frozenset of the record IDs whose
    state (`record_state`) is "unassigned" or "conflicting".

    Together with the members of `confirmed_groups` these are all the record IDs of the mapping,
    each exactly once: a record is pending if and only if it is in no confirmed group. Only the
    IDs are returned: no reason, no etymon IDs, no count, and nothing is resolved. IDs are
    opaque: never trimmed, case-folded, parsed or changed. The order of the mapping does not
    matter. Inputs are assumed well formed and are not modified; raw links are not consumed,
    nothing is scored and no file is read."""
    return frozenset(
        record_id
        for record_id, etymon_ids in etymon_ids_by_record.items()
        if record_state(etymon_ids) != "resolved"
    )
