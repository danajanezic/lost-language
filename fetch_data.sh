#!/usr/bin/env bash
# Download the outside data into data/external (about 170 MB). GitHub sources are pinned to the exact versions used.
set -euo pipefail
cd "$(dirname "$0")"; D=data/external; mkdir -p $D/wold $D/oracc $D/ids
G=https://raw.githubusercontent.com
get(){ [ -s "$D/$2" ] || curl -fsSL --retry 3 -o "$D/$2" "$1"; echo "ok $2"; }
W=$G/lexibank/wold/1df62b9bdc7292b35982aea49b4d5bd1951f6f3e/cldf
for f in forms borrowings parameters; do get $W/$f.csv wold/$f.csv; done
for f in forms languages parameters; do get $G/lexibank/ids/94d9982f2a2e3b2f8b4c352109a3e642c441d6e6/cldf/$f.csv ids/$f.csv; done
get $G/lexibank/sabor/fdb1b40d80e96808aff32194774f7fd208e64aec/cldf/forms.csv sabor_forms.csv
get $G/loanwordbank/gerstnerhungarian/a8af6a290735a71a0bcb99742b7da7a657b6a3ae/cldf/entries.csv gerstner_entries.csv
get $G/uyumyuuy/hubur/22c18cad37097d5eeaff5bc9cbe6a165f3ff46a1/src/assets/epsd2_src.json epsd2_src.json
O=$G/ckanchan/oraccjsonmirror/ef683b52a6805f39474572fecc954a9b28cfa811
get $O/cams/gkab/gloss-akk-x-stdbab.json oracc/gloss-akk-x-stdbab.json
get $O/rinap/rinap4/gloss-akk.json oracc/gloss-akk.json
get $O/saao/saa01/gloss-akk-x-neoass.json oracc/gloss-akk-x-neoass.json
get $G/nltk/nltk_data/gh-pages/packages/corpora/wordnet.zip wordnet.zip
S=$( (sha256sum $D/wordnet.zip 2>/dev/null || shasum -a 256 $D/wordnet.zip) | cut -d' ' -f1)
[ "$S" = cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59 ] || echo "note: wordnet.zip differs from the version used here; section 6 numbers may shift slightly"
