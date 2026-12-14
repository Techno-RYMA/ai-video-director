# Video Generate Pro

**Direct the cut before you spend a generation.** · [Türkçe](README.tr.md) · [Watch the guide](docs/demo.mp4) · [Director notes](DIRECTOR.md) · [MIT](LICENSE)

![A railway conductor waits under amber lights on a rain-soaked platform](demo/platform.jpg)

> A train should arrive. Instead, someone knocks from inside the locked station.

**Video Generate Pro** is an independent, open-source preproduction toolkit for reference-driven filmmaking with **Seedance 2.5**. Start with a still or a rehearsal clip. Decide when the audience sees the lantern, when they see her face, and what stays off screen. Render that timing into a guide before asking the model to perform the scene.

| 01 · FRAME | 02 · DIRECT | 03 · REVIEW |
| --- | --- | --- |
| Plan crops and camera cues in seconds | Assign one job to each visual reference | Inspect the first, middle and last frame of every shot |
| MP4 · H.264 | Prompt + numbered inputs | Contact sheet + cut list + ZIP |

## Try the 12-second scene

Open **index.html** locally for an interactive English/Turkish demo, shot selector, copyable prompt, FAQ and first-pass calculator. Switch to English with **EN**. No server or account needed. The demo shows a silent storyboard rendered from one generated still. The final performance and sound are directions for a model.

| Time | Frame | What changes |
| --- | --- | --- |
| 00–04 | Wide | A headlight draws the eye down the wet tracks. |
| 04–07 | Insert | The lantern fills the frame as the train sound dies. |
| 07–12 | Close | Two knocks come from behind her. Cut before she turns. |

![Nine frames in three rows showing the wide shot, lantern and profile](docs/frames.jpg)

## Build a scene pack

Install Python 3.10+, [FFmpeg](https://ffmpeg.org/download.html) with libx264 and ffprobe on PATH. Run from the extracted repository in a fresh virtual environment.

```sh
python -m pip install -r requirements.txt
python vgp.py
```

Open **build/take-01/guide.qc.jpg**. Read each row left to right. At 24 fps the cuts occur at frames 96 and 168, with 288 total frames. Review **guide.cuts.json** for exact boundaries. Extract **scene.zip** and attach only the two media files in order.

1. **guide.mp4** controls framing and timing.
2. **platform.jpg** anchors the face, wardrobe, prop and location.
3. Paste [the prompt](demo/prompt.txt) and bind references using the service's own controls. Review duration and cost before generating.
4. Keep [handoff.md](demo/handoff.md) with the approved output. Record differences before designing the next shot.

## Make it yours

Copy **demo/** to **private/scene01/**. Replace the image, update the prompt and handoff, and edit [plan.json](demo/plan.json). Use trusted local media with simple filenames in the same directory. Review the contents before sharing. A fresh output folder prevents accidental replacement.

```sh
python vgp.py private/scene01/plan.json --out build/scene01
python -m unittest discover -s tests -v
```

| Plan field | Meaning |
| --- | --- |
| target / guide | Output story seconds and guide seconds. A 24-second target with a 12-second guide halves guide timings. Tell the model explicitly. |
| from / to | Normalized center X, Y and zoom ≥ 1. Crops clamp to the edges. |
| file / duration | Local source and intended story duration. Durations must add up to target. |
| in / source_duration | For a clip, set start and span in source seconds. Example below. |
| images / tags | Ordered images and corresponding labels, video first. Match the prompt exactly. |
| dialogue / extra | For dialogue set true and include an SRT filename in extra. Verify translation and sync by ear. |

```json
{"file":"rehearsal.mp4","in":1.5,"source_duration":4,"duration":4}
```

Use actual motion for a handoff, a crossing or a stunt. A crop cannot simulate physical contact. The scripts check structure, timing and packaging. A human reviews identity, geography, acting and audio.

## Optional 3D rehearsal

[Render the three setups in Blender](DIRECTOR.md). The included script builds a small platform set and animates the camera.

![Three camera setups from the Blender rehearsal](docs/blocking.jpg)

## The 90% goal

**Target only. No measured Seedance acceptance rate yet.** Read the [evaluation protocol](BENCHMARK.md). Help us learn which shots fail by contributing reproducible examples, including unsuccessful ones.

## FAQ

<details>
<summary>Does it generate the final film?</summary>

It renders the framing guide, contact sheet and upload ZIP. You start the final generation in the service you choose.

</details>

<details>
<summary>How do I use Seedance 2.5?</summary>

Choose a mode that accepts multiple references. Assign the video to timing and the image to appearance. Verify the chips in the interface and check the durations available to your account.

</details>

<details>
<summary>What does it cost?</summary>

The code is MIT licensed. The local demo spends no model credits. External generation services have their own terms and fees.

</details>

<details>
<summary>Why does the face drift?</summary>

Separate competing wardrobe and face cues. Assign one portrait to identity and one frame to wardrobe. Inspect the generated face after each cut.

</details>

<details>
<summary>Can I supply motion?</summary>

Yes. Specify a clip start and source duration. Rehearse contact and walking in actual footage or 3D before using it as a guide.

</details>

<details>
<summary>Is 90% a measured result?</summary>

It is a design target. A performance claim needs predefined scenes, first outputs and independent review. We have no published model success rate.

</details>

<details>
<summary>How do I fix a bad take?</summary>

Find the first bad frame. Preserve the cut, performer and light while changing one action. Compare both versions at the same timecode.

</details>

<details>
<summary>How do I resume in a new session?</summary>

Provide the approved clip with handoff.md. Verify direction and prop ownership against the real final frame.

</details>

## Contribute

Open an issue with platform, Python and FFmpeg versions, sanitized plan, expected cut and observed frame. Include only media you can redistribute. For changes, run the tests above and include a contact sheet if framing changed.

Built by **Techno-RYMA**. MIT for this toolkit and its documentation. The example still was AI-generated for this project. No model weights or vendor services are distributed. Independent of ByteDance and Dreamina. [Seedance 2.5 overview](https://seed.bytedance.com/en/seedance2_5) · [Dreamina](https://dreamina.capcut.com/seedance).
