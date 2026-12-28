"""Where the data lives. Run fetch_data.sh once to fill data/external."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
DATA=str(ROOT/'data')+'/'
EXT=DATA+'external/'
WIKT=DATA+'wiktionary/'
