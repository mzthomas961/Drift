# Hopple

A daily word game, coming to hopple.io. Sail from a start word to a target word by meaning. Every hop has to be one of the 100 words closest in meaning to your last word. Try to land in as few hops as par.

Inspired by Krillion and Chainle.

## How it works

- Every word is a GloVe vector (`glove-wiki-gigaword-100`), quantized to int8.
- A hop from word A to word B is valid if B is among A's 100 nearest neighbors (cosine similarity) out of the 11,833-word list.
- Each hop shows its rank relative to the target (lower is closer).
- Puzzles are precomputed: start/target pairs from a hand-picked noun list, exactly 4 or 5 hops apart, each with a stored shortest route. The daily puzzle is picked by date, starting at #1 on 2026-12-16.
- Everything runs client side. No backend.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole game: pixel-art header, UI, and game logic |
| `data.json` | Word list, base64 int8 vectors, hop size `K`, and the 296 daily puzzles |
| `scripts/vocab.py` | Builds the word list from `wordfreq` + GloVe, prints sample hop ranks |
| `scripts/graph.py` | Builds the hop graph and measures path lengths between puzzle words |
| `scripts/puzzles.py` | Picks puzzles, solves shortest routes, writes `data.json` |

## Run it locally

`index.html` fetches `data.json`, so serve the folder instead of opening the file directly:

```bash
python -m http.server 8000
# open http://localhost:8000
```

## Rebuild the data

```bash
pip install -r requirements.txt
python scripts/vocab.py            # downloads GloVe (~130 MB) on first run, writes build/
python scripts/graph.py 100 0.99   # hop size K=100; second arg is unused (cosine override off)
python scripts/puzzles.py          # writes data.json
```

To change the game, edit these and rebuild:

- **Start/target words:** the `pool` list in `scripts/graph.py`
- **Hop size:** `K` in `scripts/puzzles.py` (and pass the same value to `graph.py`)
- **Vocabulary size:** the `14000` cutoff in `scripts/vocab.py`

The build is deterministic: the same inputs reproduce the same `data.json`.
