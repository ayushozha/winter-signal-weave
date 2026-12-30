# Signal Weave

Compare how eight channels move together and inspect which relationships survive a change in recording gain.

[Open Signal Weave](https://winterlabs.srv1165436.hstgr.cloud/signal-weave/) · [Watch the 18-second film](https://winterlabs.srv1165436.hstgr.cloud/signal-weave/watch.html) · [Read the project notes](projects/signal-weave/README.md)

[![Signal Weave film poster](projects/signal-weave/poster.jpg)](https://winterlabs.srv1165436.hstgr.cloud/signal-weave/watch.html)

Built for [Low Cost Motor Imagery Decoding for Rehab (Cross Subject)](https://www.kaggle.com/competitions/low-cost-motor-imagery-decoding-for-rehab-cross-subject). OpenAI Codex developed the project and tests at Ayush Ojha’s request. See the [full credits and limitations](projects/signal-weave/README.md) for the methods, data and tools used.

## Run locally

Use Node.js 22 or newer and Python 3.12 from the repository root. The browser build uses Node's built-in modules.

```sh
npm test
npm run build
npm start
```

Open [the local app](http://127.0.0.1:8090/signal-weave/). The server binds to loopback. The film streams from Winter Labs.

## Browser checks

In a Python virtual environment, run these commands after the build. The test starts its own server for desktop and mobile checks.

```sh
python -m pip install -r test/requirements.txt
python -m playwright install chromium
python test/flows.py signal-weave
```

To test the hosted app and film playback, run `python test/flows.py signal-weave --url https://winterlabs.srv1165436.hstgr.cloud --video`.

## Source and film

The [application source](projects/signal-weave/) matches the [deployed project snapshot](https://github.com/ayushozha/winter-labs-2026/tree/13cacecd8fa3fef98d2916a39995440928a303d0/projects/signal-weave/) byte for byte. The per-project build and test runner are adapted for this repository.

The [Motion Studio composition](https://github.com/ayushozha/winter-labs-2026/tree/13cacecd8fa3fef98d2916a39995440928a303d0/motion/signal-weave) includes the creative brief and render checks. [Download the MP4](https://winterlabs.srv1165436.hstgr.cloud/films/signal-weave.mp4). The film’s SHA-256 digest is `03fe803c54c6bf9bd8b26ae247c296baa1c4510d5f7168c1cd0489f51b9362d0`.
