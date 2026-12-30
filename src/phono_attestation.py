"""Checks on one attestation record (docs/phono/attestation.md). Standard library only.

Two separate checks, each on one part of a record:
  source_rows_valid   the combination of `source_rows_state` and `source_rows` (ticket #21)
  scalar_text_valid   one optional text field and its `<name>_state` (ticket #24)
  record_id_valid     `record_id` against `dataset`, `revision` and `form_row_id` (ticket #27)
Entry contents, joins, provenance and whole records are not checked."""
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


_MISSING_STATES = frozenset(("blank", "column_absent", "not_fetched", "join_failed"))


def scalar_text_valid(record, name):
    """True if the text field `name` and its companion `name + "_state"` fit the scalar rules:

    present                                          a string that is not empty and not only ordinary spaces
    blank, column_absent, not_fetched, join_failed   None

    Anything else gives False: a record that is not a mapping, a name that is not a non-empty
    string, either key missing, an unknown or non-string state, or a value of the wrong type.
    This check is for scalar text only: for the name "source_rows" it always gives False,
    because that field has its own rules (source_rows_valid). Nothing is changed."""
    if not isinstance(record, Mapping):
        return False
    if not isinstance(name, str) or name == "" or name == "source_rows":
        return False
    state_key = name + "_state"
    if name not in record or state_key not in record:
        return False
    state = record[state_key]
    value = record[name]
    if not isinstance(state, str):
        return False
    if state == "present":
        return isinstance(value, str) and value.strip(" ") != ""
    if state in _MISSING_STATES:
        return value is None
    return False


_DATASETS = frozenset(("wold", "ids"))
_ID_KEYS = ("record_id", "dataset", "revision", "form_row_id")


def record_id_valid(record):
    """True if the identity fields agree: `record_id`, `dataset`, `revision` and `form_row_id`
    are all strings that are not empty and not only ordinary spaces, `dataset` is "wold" or
    "ids", and `record_id` equals exactly dataset + ":" + revision + ":" + form_row_id.

    The row ID is opaque: it is not parsed, trimmed or normalized, and may itself hold colons.
    Whether the revision is a real commit, and whether the row ID is unique, is not checked.
    Other fields are ignored. Nothing is changed."""
    if not isinstance(record, Mapping):
        return False
    for key in _ID_KEYS:
        if key not in record:
            return False
        value = record[key]
        if not isinstance(value, str) or value.strip(" ") == "":
            return False
    if record["dataset"] not in _DATASETS:
        return False
    return record["record_id"] == record["dataset"] + ":" + record["revision"] + ":" + record["form_row_id"]


def record_number_valid(value):
    """True if `value` is a logical data record number: a built-in int that is 1 or more.

    Record numbers count the data records of a table from 1. Nothing is converted: a bool,
    a float (even 1.0), a string of digits, None, zero and negative numbers all give False,
    and so does an instance of a subclass of int. There is no upper bound."""
    return type(value) is int and value >= 1


_ENTRY_TEXT = ("relation", "certain", "languoid", "languoid_glottocode", "source_word",
               "source_meaning", "source_form_id", "row_comment")


def source_row_entry_valid(entry):
    """True if one entry of `source_rows` is well formed:

    source_row_id       a string that is not empty and not only ordinary spaces
    source_row_number   a logical record number (record_number_valid)
    the eight text fields relation, certain, languoid, languoid_glottocode, source_word,
    source_meaning, source_form_id, row_comment, each with its `_state` companion, following
    the scalar rules (scalar_text_valid)

    Relation and certainty text is not interpreted: any present string is accepted as it is.
    Anything else gives False: an entry that is not a mapping, a missing field or state, or a
    value that does not fit its state. Extra fields are ignored. Nothing is changed."""
    if not isinstance(entry, Mapping):
        return False
    if "source_row_id" not in entry or "source_row_number" not in entry:
        return False
    row_id = entry["source_row_id"]
    if not isinstance(row_id, str) or row_id.strip(" ") == "":
        return False
    if not record_number_valid(entry["source_row_number"]):
        return False
    return all(scalar_text_valid(entry, name) for name in _ENTRY_TEXT)


def source_rows_in_file_order(rows):
    """True if `rows` is a list of source-row mappings in file order: every entry is a mapping
    with a valid `source_row_number` (record_number_valid), and the numbers rise strictly from
    one entry to the next. Gaps are allowed. An empty list and a list of one entry are in order.

    Anything else gives False: a container that is not a list, an entry that is not a mapping,
    a missing or invalid number, two equal numbers, or a number lower than the one before.
    Other fields of the entries are ignored. Nothing is sorted or changed."""
    if type(rows) is not list:
        return False
    last = 0
    for entry in rows:
        if not isinstance(entry, Mapping) or "source_row_number" not in entry:
            return False
        number = entry["source_row_number"]
        if not record_number_valid(number) or number <= last:
            return False
        last = number
    return True


_JOIN_FAILED = frozenset(("no_row", "several_rows", "no_parameter_id"))
_JOINED_STATES = frozenset(("present", "blank", "column_absent", "not_fetched"))


def parameter_join_consistent(record):
    """True if `parameter_join` agrees with the states of the two joined fields,
    `parameter_name_state` and `concepticon_id_state`:

    no_row, several_rows, no_parameter_id   both states are "join_failed"
    matched                                 both states are scalar states other than "join_failed"
                                            (present, blank, column_absent, not_fetched); an empty
                                            cell after a successful join is "blank"

    Anything else gives False: a record that is not a mapping, a missing key, a label that is not
    a string or is not known. The values of the joined fields are not looked at, no join is
    carried out, other fields are ignored, and nothing is changed."""
    if not isinstance(record, Mapping):
        return False
    for key in ("parameter_join", "parameter_name_state", "concepticon_id_state"):
        if key not in record or not isinstance(record[key], str):
            return False
    join = record["parameter_join"]
    states = (record["parameter_name_state"], record["concepticon_id_state"])
    if join in _JOIN_FAILED:
        return all(s == "join_failed" for s in states)
    if join == "matched":
        return all(s in _JOINED_STATES for s in states)
    return False


_SOURCE_FILE = "cldf/forms.csv"


def source_file_valid(value):
    """True only if `value` is the string "cldf/forms.csv", the one source file an attestation
    record may name.

    Any other value gives False without raising: another path, the same path written differently
    (leading "./", a backslash, other letter case, surrounding spaces, a trailing slash, an
    absolute path), bytes, a path object, a subclass of str, None, or any other type. The value
    is only compared; no file is opened, no path is resolved, and no other field is looked at."""
    return type(value) is str and value == _SOURCE_FILE


_PINNED_REVISIONS = {
    "wold": "1df62b9bdc7292b35982aea49b4d5bd1951f6f3e",
    "ids": "94d9982f2a2e3b2f8b4c352109a3e642c441d6e6",
}


def dataset_revision_valid(dataset, revision):
    """True only for the two pinned pairs of `fetch_data.sh`:

    dataset "wold" with revision "1df62b9bdc7292b35982aea49b4d5bd1951f6f3e"
    dataset "ids"  with revision "94d9982f2a2e3b2f8b4c352109a3e642c441d6e6"

    Anything else gives False without raising: the two revisions swapped, a shortened or
    lengthened hash, a changed character, upper case, surrounding spaces, another dataset name,
    or a value that is not exactly a str (bytes, None, numbers, containers, a subclass of str).
    The two values are only compared; nothing is normalized, no file or network is touched, and
    no record is looked at."""
    if type(dataset) is not str or type(revision) is not str:
        return False
    return _PINNED_REVISIONS.get(dataset) == revision


def language_id_valid(value):
    """True if `value` can stand as the required `language_id` of an attestation record: a
    string that is not empty and not only ordinary spaces, the same rule the identity fields
    follow (record_id_valid).

    The ID is opaque text. Punctuation, digits, non-ASCII characters and inner or outer spaces
    around other characters are all accepted as they are; nothing is trimmed, normalized or
    looked up in any language table. Anything that is not a string (None, bytes, numbers,
    containers, a mapping) gives False without raising. No other field is looked at."""
    return isinstance(value, str) and value.strip(" ") != ""


_FORM_TEXT_FIELDS = ("form", "value", "segments", "original_script")


def form_text_fields_valid(record):
    """True if all four form text fields of `record` pass scalar_text_valid, each with its own
    state: `form`, `value`, `segments` and `original_script`, with `form_state`, `value_state`,
    `segments_state` and `original_script_state`.

    The four are judged independently, so any mix of valid states passes (one present, another
    blank, another not_fetched). One failing pair makes the whole check False: a missing key, an
    unknown or non-string state, a present value that is empty or only ordinary spaces, or a
    value beside a missing state. A record that is not a mapping gives False. Other fields are
    ignored, no dataset rule is applied, nothing is normalized and nothing is changed."""
    if not isinstance(record, Mapping):
        return False
    return all(scalar_text_valid(record, name) for name in _FORM_TEXT_FIELDS)


_ANNOTATION_FIELDS = ("borrowed", "calqued", "age", "loan", "cognacy", "comment")


def annotation_fields_valid(record):
    """True if all six annotation fields of `record` pass scalar_text_valid, each with its own
    state: `borrowed`, `calqued`, `age`, `loan`, `cognacy` and `comment`, with `borrowed_state`,
    `calqued_state`, `age_state`, `loan_state`, `cognacy_state` and `comment_state`.

    The six are judged independently, so any mix of valid states passes (one present, another
    blank, another column_absent). One failing pair makes the whole check False: a missing key, an
    unknown or non-string state, a present value that is empty or only ordinary spaces, or a
    value beside a missing state. A record that is not a mapping gives False. Other fields are
    ignored, the text is not parsed, no dataset rule is applied, nothing is normalized and nothing
    is changed."""
    if not isinstance(record, Mapping):
        return False
    return all(scalar_text_valid(record, name) for name in _ANNOTATION_FIELDS)


_PARAMETER_TEXT_FIELDS = ("parameter_id", "parameter_name", "concepticon_id")


def parameter_text_fields_valid(record):
    """True if the three parameter text fields of `record` pass scalar_text_valid, each with its
    own state: `parameter_id`, `parameter_name` and `concepticon_id`, with `parameter_id_state`,
    `parameter_name_state` and `concepticon_id_state`.

    The three are judged independently, so any mix of valid states passes (one present, another
    blank, another join_failed). One failing pair makes the whole check False: a missing key, an
    unknown or non-string state, a present value that is empty or only ordinary spaces, or a
    value beside a missing state. A record that is not a mapping gives False. Other fields are
    ignored, `parameter_join` included (parameter_join_consistent judges it); nothing is looked
    up or joined, the values are opaque text, nothing is normalized and nothing is changed."""
    if not isinstance(record, Mapping):
        return False
    return all(scalar_text_valid(record, name) for name in _PARAMETER_TEXT_FIELDS)


def source_row_collection_valid(record):
    """True if the source-row collection of one `record` is valid as a whole, combining
    source_rows_valid, source_rows_in_file_order and source_row_entry_valid:

    table_not_fetched  `source_rows` is None
    lookup_empty       `source_rows` is an empty list
    matched            `source_rows` is a list with one entry or more, the entries' record
                       numbers rise strictly (file order), and every entry is well formed

    Anything else gives False: a record that is not a mapping, a missing key, an unknown or
    non-string state, a container that does not fit the state, entries out of order or with
    equal numbers, or any single bad entry. Order and entry checks are independent: either
    failing alone is enough. Other fields of the record are ignored. Nothing is sorted,
    normalized or changed, and no dataset rule is applied."""
    if not source_rows_valid(record):
        return False
    rows = record["source_rows"]
    if record["source_rows_state"] != _MATCHED:
        return True
    return source_rows_in_file_order(rows) and all(source_row_entry_valid(e) for e in rows)


_IDENTITY_LOCATION_KEYS = ("record_id", "dataset", "revision", "form_row_id", "language_id",
                           "form_row_number", "source_file")


def record_identity_location_valid(record):
    """True if the identity and source location of one `record` hold together. All seven keys
    must be present: `record_id`, `dataset`, `revision`, `form_row_id`, `language_id`,
    `form_row_number` and `source_file`, and each component check must pass:

    record_id_valid(record)                       the four identity fields agree
    dataset_revision_valid(dataset, revision)     the pair is one of the two pinned ones
    language_id_valid(language_id)                a usable language ID
    record_number_valid(form_row_number)          a logical record number (a bool is not one)
    source_file_valid(source_file)                exactly "cldf/forms.csv"

    The checks are independent: an identity that is consistent but names an unpinned revision
    gives False, and so does any other single failure. `form_row_id` stays opaque: it is not
    parsed, trimmed or normalized and may hold colons. A record that is not a mapping, or that
    lacks a key, gives False. Other fields are ignored. Nothing is normalized or changed, no file
    is opened, and no other record is looked at."""
    if not isinstance(record, Mapping):
        return False
    if any(key not in record for key in _IDENTITY_LOCATION_KEYS):
        return False
    return (record_id_valid(record)
            and dataset_revision_valid(record["dataset"], record["revision"])
            and language_id_valid(record["language_id"])
            and record_number_valid(record["form_row_number"])
            and source_file_valid(record["source_file"]))


def parameter_fields_and_join_valid(record):
    """True if the parameter fields of one `record` are valid together: the three text fields
    pass parameter_text_fields_valid (`parameter_id`, `parameter_name`, `concepticon_id`, each
    with its state) and `parameter_join` agrees with the two joined states
    (parameter_join_consistent).

    Both checks must pass; each is applied as it stands and neither is relaxed or extended.
    So valid text pairs with a join label that contradicts their states give False, and so do
    consistent join states beside a text pair that does not fit its state. A record that is not
    a mapping, or that lacks a field either check needs, gives False. Other fields are ignored.
    No join is carried out, nothing is normalized or changed, and no file is read."""
    return parameter_text_fields_valid(record) and parameter_join_consistent(record)


_REQUIRED_TOP_LEVEL_KEYS = (
    "record_id", "dataset", "revision", "source_file", "form_row_id", "form_row_number",
    "language_id",
    "form", "form_state", "value", "value_state", "segments", "segments_state",
    "original_script", "original_script_state",
    "parameter_id", "parameter_id_state", "parameter_join",
    "parameter_name", "parameter_name_state", "concepticon_id", "concepticon_id_state",
    "borrowed", "borrowed_state", "calqued", "calqued_state", "age", "age_state",
    "loan", "loan_state", "cognacy", "cognacy_state", "comment", "comment_state",
    "source_rows", "source_rows_state",
)


def required_top_level_keys_present(record):
    """True if `record` is a mapping that has every top-level key the contract requires
    (docs/phono/attestation.md): the identity and location keys, `language_id`, each optional
    text field with its `<name>_state`, `parameter_join`, and `source_rows` with
    `source_rows_state` (ticket #75).

    Presence only. A key whose value is null counts as present. Values, nested entries and
    dataset rules are not looked at, keys beyond the required ones are ignored, and this is not
    a check of the whole record. A `record` that is not a mapping gives False. Nothing is
    changed and no file is read."""
    if not isinstance(record, Mapping):
        return False
    return all(key in record for key in _REQUIRED_TOP_LEVEL_KEYS)


def attestation_structure_valid(record):
    """True if one `record` is structurally consistent under the contract
    (docs/phono/attestation.md): all six existing checks pass on it (ticket #78).

    required_top_level_keys_present   every required top-level key is there
    record_identity_location_valid    identity, pinned dataset and revision, language, row
                                      number and source file
    form_text_fields_valid            form, value, segments, original_script with their states
    parameter_fields_and_join_valid   the parameter text fields and the join label
    annotation_fields_valid           borrowed, calqued, age, loan, cognacy, comment
    source_row_collection_valid       the source-row state, container, order and entries

    Each check is applied as it stands; none is relaxed, extended or replaced, and a single
    failing check gives False. A `record` that is not a mapping gives False. Keys the checks do
    not use are ignored. This says only that the parts fit the contract's structure: no rule
    tied to one dataset is added, no other record is looked at, nothing is normalized or
    changed, and no file is read."""
    return (required_top_level_keys_present(record)
            and record_identity_location_valid(record)
            and form_text_fields_valid(record)
            and parameter_fields_and_join_valid(record)
            and annotation_fields_valid(record)
            and source_row_collection_valid(record))


_LOOKUP_STATES_BY_DATASET = {
    "wold": frozenset((_MATCHED, _LOOKUP_EMPTY)),
    "ids": frozenset((_TABLE_NOT_FETCHED,)),
}


def dataset_lookup_state_compatible(record):
    """True if `dataset` and `source_rows_state` of one `record` go together as the contract
    says of the pinned files (docs/phono/attestation.md, "Source rows"; ticket #80):

    dataset "wold"   source_rows_state "matched" or "lookup_empty"
    dataset "ids"    source_rows_state "table_not_fetched"

    Anything else gives False: a record that is not a mapping, either key missing, a value that
    is not exactly a str, an unknown dataset or state label, "wold" with "table_not_fetched",
    or "ids" with "matched" or "lookup_empty". Only these two labels are compared. `source_rows`
    and its entries, the revision and every other field are not looked at. Nothing is
    normalized or changed, no file is read, and no other check calls this one."""
    if not isinstance(record, Mapping):
        return False
    if "dataset" not in record or "source_rows_state" not in record:
        return False
    dataset, state = record["dataset"], record["source_rows_state"]
    if type(dataset) is not str or type(state) is not str:
        return False
    return state in _LOOKUP_STATES_BY_DATASET.get(dataset, ())


_PRESENT_OR_BLANK = frozenset(("present", "blank"))
_ANNOTATION_STATES_BY_DATASET = {
    "wold": {"borrowed_state": _PRESENT_OR_BLANK, "calqued_state": _PRESENT_OR_BLANK,
             "age_state": _PRESENT_OR_BLANK, "loan_state": _PRESENT_OR_BLANK,
             "cognacy_state": frozenset(("column_absent",))},
    "ids": {"borrowed_state": frozenset(("column_absent",)),
            "calqued_state": frozenset(("column_absent",)),
            "age_state": frozenset(("column_absent",)),
            "loan_state": frozenset(("blank",)), "cognacy_state": frozenset(("blank",))},
}


def dataset_annotation_states_compatible(record):
    """True if `dataset` and the five annotation states of one `record` go together as the
    contract and the headers of the pinned `forms.csv` files say (docs/phono/attestation.md;
    ticket #82):

    dataset "wold"   borrowed_state, calqued_state, age_state, loan_state each "present" or
                     "blank" (the columns exist); cognacy_state "column_absent"
    dataset "ids"    borrowed_state, calqued_state, age_state "column_absent";
                     loan_state and cognacy_state "blank" (the columns exist and are empty in
                     every row of the pinned file)

    All six keys are required. Anything else gives False: a record that is not a mapping, a
    missing key, a value that is not exactly a str, an unknown dataset, or a state other than
    those listed for that dataset. Only these six labels are compared. The fields the states
    belong to, `comment_state` and every other key are not looked at, and "blank" is not read
    as meaning anything about the word. Nothing is normalized or changed, no file is read, and
    no other check calls this one."""
    if not isinstance(record, Mapping):
        return False
    if "dataset" not in record or type(record["dataset"]) is not str:
        return False
    allowed = _ANNOTATION_STATES_BY_DATASET.get(record["dataset"])
    if allowed is None:
        return False
    for key, states in allowed.items():
        if key not in record or type(record[key]) is not str or record[key] not in states:
            return False
    return True


_ORIGINAL_SCRIPT_STATES_BY_DATASET = {
    "wold": _PRESENT_OR_BLANK,
    "ids": frozenset(("column_absent",)),
}


def dataset_original_script_state_compatible(record):
    """True if `dataset` and `original_script_state` of one `record` go together as the
    contract and the headers of the pinned `forms.csv` files say (docs/phono/attestation.md;
    ticket #85):

    dataset "wold"   original_script_state "present" or "blank" (the column exists)
    dataset "ids"    original_script_state "column_absent"

    Anything else gives False: a record that is not a mapping, either key missing, a value that
    is not exactly a str, an unknown dataset, or any other state for that dataset
    ("column_absent", "not_fetched" or "join_failed" for wold; "present", "blank",
    "not_fetched" or "join_failed" for ids). Only these two labels are compared.
    `original_script` itself and every other field are not looked at. Nothing is normalized or
    changed, no file is read, and no other check calls this one."""
    if not isinstance(record, Mapping):
        return False
    if "dataset" not in record or "original_script_state" not in record:
        return False
    dataset, state = record["dataset"], record["original_script_state"]
    if type(dataset) is not str or type(state) is not str:
        return False
    return state in _ORIGINAL_SCRIPT_STATES_BY_DATASET.get(dataset, ())


def dataset_states_compatible(record):
    """True if all three dataset compatibility checks pass on one `record` (ticket #87):

    dataset_lookup_state_compatible            `dataset` against `source_rows_state`
    dataset_annotation_states_compatible       `dataset` against the five annotation states
    dataset_original_script_state_compatible   `dataset` against `original_script_state`

    Each check is applied as it stands; none is relaxed, extended or replaced, and one failing
    check gives False. So a record that is not a mapping, or that lacks a key any of the three
    needs, gives False. Keys the three do not use are ignored. This is not a structural check:
    values, entries, the revision and the other states are not looked at, no rule is added,
    nothing is normalized or changed, no file is read, and no other check calls this one."""
    return (dataset_lookup_state_compatible(record)
            and dataset_annotation_states_compatible(record)
            and dataset_original_script_state_compatible(record))


def attestation_record_valid(record):
    """True if one `record` passes both checks on the same record (ticket #89):

    attestation_structure_valid   the parts fit the contract's structure
    dataset_states_compatible     the dataset goes with its lookup, annotation and
                                  original-script states as the pinned files have them

    Each is applied as it stands; neither is relaxed, extended or replaced, and one failing
    check gives False. So a record that is not a mapping, or that lacks a key either check
    needs, gives False. Keys the two do not use are ignored. No rule is added, no other record
    is looked at, nothing is normalized or changed, no file is read, and no other check calls
    this one."""
    return attestation_structure_valid(record) and dataset_states_compatible(record)
