# Signal Weave

Compare how eight channels move together and inspect which relationships survive a change in recording gain.

Built for [Low Cost Motor Imagery Decoding for Rehab (Cross Subject)](https://www.kaggle.com/competitions/low-cost-motor-imagery-decoding-for-rehab-cross-subject).

## Run locally

Run `python -m http.server 8000` in this folder. Open http://localhost:8000 in a browser. Run `node --test engine.test.mjs` for unit tests.

## Method

The browser shows a synthetic covariance matrix before and after per-channel normalization. Try a different signal coupling, then switch to correlation to remove the gain difference. The submitted pipeline takes band-limited covariance features from log matrix transforms of normalized correlations across sensors. Shrinkage stabilizes weak directions and a single logistic classifier fits the pooled training participants. It refuses any test participant used for training.

Use Python, NumPy and scikit-learn. Run python decode.py cues.csv. Build cues.csv from the official event markers with fields file,columns,start,subject,label,ID. Each row points to one local CSV with one header line, eight zero-based channel indices separated by spaces, a zero-based cue start row at 250 Hz, a subject identifier, the rest or move label or blank for test windows and the exact test ID. Preserve the organizer’s test ordering. Five seconds of samples per cue are required. Real markers and files are not bundled. Do not transfer records between competitions. The browser inspector uses synthetic signals only and has no clinical or device-control function.

## Scope

Kaggle’s cross-subject ML category requires a separate dataset, a single pipeline and chronological predictions in ID,TARGET format. Entry requires review of organizer email and eligibility terms. Keep all datasets separate. No AutoML is used.

The browser examples are synthetic. No credentials or external requests are needed for the demo. OpenAI Codex developed this project. The code is released under MIT. Fonts remain under their accompanying OFL licenses.
