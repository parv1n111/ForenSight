# DVR/NVR Forensic Tool — Starter Prototype

This is a working starting point. It already runs end to end: pick a vendor,
run the pipeline, see hashes, see blockchain blocks, and try the live
tamper-detection demo.

## What "parsing" actually means (in plain terms)

A DVR's hard drive is just a huge sequence of bytes. Each vendor arranges
those bytes differently — where video clips start, where their timestamps
are stored, how the file list is laid out. "Parsing" means writing code that
knows exactly where to look in those bytes for a specific vendor, and pulls
out a clean list like:

    [{filename: "CH01_...", start_time: "...", end_time: "...", channel: 1}, ...]

That's it. It's just "read raw bytes in a known layout, output a clean list."
In this starter project, that clean list is already provided for you as
JSON files in `backend/data/` — standing in for what a real parser's output
looks like, so the rest of the system (hashing, blockchain, timeline, UI)
can be built and tested right now without needing a real parser finished
first.

## Folder layout

```
dvrsite/
  backend/
    app.py          <- the whole backend: run this file
    data/
      dahua.json       <- pre-computed "parsed" output for Dahua
      hikvision.json    <- same, for Hikvision
      cpplus.json        <- same, for CP Plus (Dahua-derived)
      tplink.json          <- same, for TP-Link (identification-only)
  frontend/
    index.html      <- the whole website: open this file in a browser
```

## How to run it, step by step

1. Open a terminal in the `backend` folder.
2. Run: `pip install flask flask-cors`
3. Run: `python app.py`
   You should see it say it's running on `http://localhost:5000`. Leave
   this terminal open — this is your server.
4. Open `frontend/index.html` directly in your browser (just double-click
   it, no server needed for the frontend).
5. Pick a vendor from the dropdown, click "Run Pipeline". Watch the stages
   appear, then check the ledger table below and click "Verify Integrity".
6. Click "⚠ Tamper Demo" then "Verify Integrity" again — this is your
   live proof-of-concept moment for the demo: it will now say the chain is
   invalid and tell you exactly which block was altered.

## Where to plug in a REAL parser later

Open `backend/app.py` and find the function `load_vendor_data()`. Right now
it just reads a JSON file. When Tech 1's real Hikvision/Dahua parser is
ready, change this function so that instead of `json.load(f)`, it calls
your real parser function and returns the same shaped data (a list of
clips with filename/start_time/end_time/channel). Nothing else in the file
needs to change — every other stage (hashing, blockchain, recovery,
timeline) already works off whatever this function returns.

## Where the blockchain code is

Also in `backend/app.py`, top section: the `Block` class, `add_block()`,
and `verify_chain()`. This is a genuinely real, working hash-linked chain
(not a mock) — it's just not built on Hyperledger Fabric. Every time a
clip is hashed, a real block gets added referencing the previous block's
hash. `verify_chain()` recomputes every block's hash and checks the chain
is unbroken — that's what the tamper demo proves live.

## Making it look better (UI/UX)

The current `frontend/index.html` is intentionally plain so it's easy to
understand and edit. To make it look professional fast:

1. Go to v0.dev or bolt.new.
2. Prompt: "Redesign this into a polished dashboard for a digital
   forensics tool, keep the same functionality: vendor selector, pipeline
   stage list, blockchain ledger table, verify button, tamper demo
   button." Paste in this `index.html` as reference if the tool allows it.
3. Keep the same `fetch()` calls to `http://localhost:5000/api/...` in
   whatever new frontend you get — don't change the backend, just the look.

## Adding real cybersecurity basics later

- Add a simple login check at the top of each Flask route in `app.py`
  (a hardcoded username/password check is enough for a prototype demo).
- In `run_pipeline()`, validate `vendor` against an allowed list before
  using it (already partially done via `load_vendor_data` returning `None`
  for unknown vendors).
