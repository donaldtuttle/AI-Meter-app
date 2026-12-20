# AI Meter

**[Open AI Meter](https://donaldtuttle.github.io/AI-Meter-app/)** · [Open all three apps](https://donaldtuttle.github.io/R12-app/suite.html)

**[Download R12 Live Recorder for Windows](https://github.com/donaldtuttle/R12-app/raw/refs/heads/main/downloads/R12-Live-Recorder-2.1-Windows.zip)** · [Setup and first experiment](https://github.com/donaldtuttle/R12-app/tree/main/recorder#readme)

## What it is

AI Meter plays back a recorded AI response one piece of text at a time. Each piece is called a *token*. You can see which token the model picked and how it scored the other options at that step.

A separate simulation called R¹² follows the recording. Its two lines show how well the simulation lines up with its inputs and how closely its current state matches its own estimate.

## Why it matters

Can the words stay exactly the same while the charts change? Turning off memory in the simulation lets you test that question. The recorded answer stays fixed, so you can see what memory contributes to the simulation alone.

## Quick start

1. Open AI Meter. The built-in demo uses invented text and scores. You don’t need a model or a recording.
2. Choose **Go to step 118**, then **Disable recall after this step**.
3. Press **Play**. Compare the solid lines with the dashed ones. The simulation states first differ at **step 119**.
4. Choose **Clear comparison**. The dashed lines disappear. The words stay the same.

[Open Recall comparison](https://donaldtuttle.github.io/AI-Meter-app/recall.html) to compare averages over the remaining steps.

**Explore the guides** · [R¹² Simulator](https://github.com/donaldtuttle/R12-app#readme) · [BlackBox](https://github.com/donaldtuttle/BlackBox-app#readme) · [AI Meter](https://github.com/donaldtuttle/AI-Meter-app#readme)

## Test what recall contributes

Open **Recall comparison → Batch**. Keep the synthetic sequence, seeds 0 through 255 and the cutoff at step 118. Choose a primary outcome before running. The comparison pairs each seed with itself and holds the tokens and probabilities fixed.

- **Coherence (ρ)** measures internal state-input alignment and steering. Injecting a vector changes part of what this score measures. An increase alone cannot establish useful memory or a correct answer.
- **External prediction error** measures how far the incoming observer state is from the next raw 12D input before recall, noise or updating. Lower is better. This measures tracking of the encoded input. It does not score the model's text.

The table compares recall on, recall off and six controls matched to the reference injection length at every step. Compare stored summaries with the running average and state echo. On the demo, both store-free directions come close to the coherence of normal recall. Turning recall off reduces coherence and lowers external error in all 256 seed pairs. These results concern one sequence and cutoff.

[Benchmark methods and replay instructions](https://github.com/donaldtuttle/state-dynamics-engine/tree/8d907d18d03b3454172431f10e7050994970cf16/apps/simulator/batch) · [Mobile screenshot](docs/phase-1/recall-controls-390x844.png) · [Desktop screenshot](docs/phase-1/recall-controls-1440x950.png)

## Reading the charts

- **Coherence (ρ)** combines how closely the state lines up with the input, how strong the input and changes are, and the previous score.
- **P_Conf** measures how closely the simulation agrees with its own estimate. A high value cannot tell you whether the answer is correct.
- **Ranked choices** show alternatives for one token given the preceding words. They don’t reveal hidden thoughts or a complete alternate answer.

## Open and save a recording

Choose **Open JSON** and select a file on your device.

| File | What you’ll see |
|---|---|
| `qosmos-r12-*.json` | Twelve simulation values, inputs and events. Press **Play** to restart from step 0. |
| `R12-local-*.json` | Recorded text, token scores and simulation charts. |
| `BlackBox-Meter-*.json` | The selected run from a saved Meter trace that includes its original token records. |

**Save R¹² JSON** preserves the original simulator file. The temporary recall comparison stays on screen and disappears when you reload. Use **Download again** if you missed the download, or **Share / Save to Files** where supported.

For token recordings, **Save Meter JSON** keeps the recording. **Save BlackBox trace** exports the selected run. **Inspect in BlackBox** opens the original run directly.

## Privacy

Playback runs locally and makes no model calls. For live capture, start the Windows recorder linked above. Files can include prompts and answers, so keep them private.


## Suite integration and offline use

- [R¹² Simulator](https://donaldtuttle.github.io/R12-app/) exports native sessions that Meter can replay and save without changing the original bytes.
- [BlackBox](https://donaldtuttle.github.io/BlackBox-app/) opens Meter traces and native sessions. Use **Inspect in BlackBox** for a local in-memory handoff.
- [All three apps](https://donaldtuttle.github.io/R12-app/suite.html) remain available as a single offline-capable suite. [Legacy Meter URL](https://donaldtuttle.github.io/R12-app/meter/) remains supported.

Download [index.html](https://github.com/donaldtuttle/AI-Meter-app/raw/refs/heads/main/index.html) and [recall.html](https://github.com/donaldtuttle/AI-Meter-app/raw/refs/heads/main/recall.html) for standalone local playback. Hosted inspection requires the Pages origin; offline, save the JSON and load it in BlackBox or use the single-file suite.

## Source and maintenance

The standalone repository is extracted from the public R12-app Meter at [4f51131](https://github.com/donaldtuttle/R12-app/tree/4f51131ab3763227cc3b34d3d8b5d75771a92e89/meter). The original observer is unchanged. The Recall page embeds the verified Batch module. Run `tools/attach-batch.py` with the pinned module and commit from the [browser workflow](.github/workflows/research-suite.yml). Add `--check` to verify the module and script policy. Regenerate the legacy pages and suite using the R12-app builder. The recorder stays at R12-app, with a single canonical download.

See [LICENSE](LICENSE), [NOTICE](NOTICE) and embedded notices. The observer is an experimental simulation, not a measurement of model correctness or hidden reasoning. Only synthetic examples are included.
