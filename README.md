# AI Video Director — From Your Story to Your Movie 🎬

### AI filmmaking with ChatGPT & Claude — optimized for Seedance 2.5, adaptable to other video models

**Describe the scene. Let your assistant direct the shoot. Render the final take in Seedance 2.5, Google Flow / Veo, HappyWan / Wan, Kling, Sora or your preferred video generator.**

**One directing method, multiple video platforms.** Seedance 2.5 remains our primary reference-driven workflow. The same scene planning, motion rehearsal, timed prompts and continuity method can be adapted to other platforms.

> **8 out of 10 successful scene directions** — In 8 of 10 video trials, our team found that the shot plan, prompt and references worked together to achieve the intended scene. This small sample does not predict how many videos will be usable.
>
> The skill directs the scene. It does not enhance image quality. Planning errors, missing instructions and conflicting references count against the direction score. A model ignoring clear instructions affects the video assessment, not the direction score. [Scoring method](BENCHMARK.md)

[**Download the skill ZIP**](https://github.com/Techno-RYMA/ai-video-director/raw/refs/heads/main/adapters/ai-video-director.zip) · [Live website](https://techno-ryma.github.io/ai-video-director/) · [Release](https://github.com/Techno-RYMA/ai-video-director/releases/tag/v1.2.0) · [Türkçe](README.tr.md) · [Quick start](START.md#english) · [Watch the framing guide](docs/demo.mp4)

[![Version](https://img.shields.io/badge/version-1.2-ff7846)](START.md) [![MIT](https://img.shields.io/badge/license-MIT-098b80)](LICENSE) [![Scene check](https://github.com/Techno-RYMA/ai-video-director/actions/workflows/test.yml/badge.svg)](https://github.com/Techno-RYMA/ai-video-director/actions/workflows/test.yml)

1. **Start in ChatGPT or Claude.** Import the ZIP where skill import is available. If your chat can extract files, attach it and try the request below. Text only? Paste the [ChatGPT instructions](adapters/chatgpt.txt) or the [universal brief](adapters/universal.md).
2. **Tell your story.** Include any cast, location and prop references or your last approved clip. Get a shot plan, timed prompt and reference order. With code execution and media tools, the assistant can also build a framing video and a scene ZIP.
3. **Render in your chosen video service.** Extract the returned `scene.zip`, attach the guide and images supported by your generation mode, and paste the adapted prompt. Bring the take back for review, repair or the next scene.

> Read SKILL.md in the package. A conductor waits on a rainy platform. Two knocks come from a locked room. Cut before we see who’s inside. Prepare one 12-second Seedance 2.5 scene using the included platform image. If your environment supports it, deliver the scene ZIP and a separate prompt.

**No local installation needed to start.** The ZIP bundles directing instructions, Python scripts, a Blender example and sample assets, not the programs themselves. Text-only assistants can prepare the plan and prompts but cannot render files. [Gemini](adapters/gemini.txt) is an additional text option.

![The Last Signal — a conductor, a lantern and a light in the rain](demo/platform.jpg)

## Choose your video platform

| Target | How to use AI Video Director | Experience |
| --- | --- | --- |
| **Seedance 2.5 / Dreamina** | Timed prompts, ordered image references and motion guides when supported | Primary workflow |
| **Google Flow / Veo** | Adapt the same plan to the available video and image reference controls | Encouraging manual Flow trials (waiter and car-key handoff); guide appearance leaked into one take |
| **HappyWan / Wan** | Adapt the prompt and references to the selected generation mode | Promising user-reported compatibility; no controlled benchmark yet |
| **Kling, Sora and other video generators** | Use the same shot plan, adapting duration, reference syntax and input types | Adaptable targets; not independently validated here |

If a generator only accepts text or a starting image, keep the choreography and timing in the prompt and omit unsupported reference bindings. A guide is a motion/framing aid, not the intended final visual style. Features and clip lengths differ by service and generation mode; there are no direct model API integrations or guaranteed success rates.

## What are we shooting?

From a single 12-second insert to a complete feature plan, keep one record of the story, the visual references and the last approved frame. Bring your own images, ask your assistant to design new ones, or combine both.

| Single Scene | Short Film | Full Movie |
| --- | --- | --- |
| One action and a precise ending | Connect the opening to a payoff | Plan every sequence and export prompts in order |
| **Series** | **Continue** | **Repair** |
| Carry decisions across episodes | Resume from an approved clip | Fix one broken cue at a time |

**Optional browser form:** [Open it online](https://techno-ryma.github.io/ai-video-director/#studio) or [download the full repository](https://github.com/Techno-RYMA/ai-video-director/archive/refs/heads/main.zip) → extract → open index.html → Try it. Write the story in your own language. Download your directing brief and give it to [ChatGPT](adapters/chatgpt.txt), [Claude](https://github.com/Techno-RYMA/ai-video-director/raw/refs/heads/main/adapters/ai-video-director.zip), [Gemini](adapters/gemini.txt) or [another assistant](adapters/universal.md).

```mermaid
flowchart TD
 A[Story and existing media] --> B[Director brief and scene list]
 B --> C{Workflow}
 C -->|Full| D[All pending prompts]
 C -->|Hybrid| E[Complete plan and next prompt]
 C -->|Step| F[One scene]
 D --> G[Reference pack and framing guide]
 E --> G
 F --> G
 G --> H[Generate in your video service]
 H --> I{Review the take}
 I -->|Repair| F
 I -->|Approve| J[Save the actual exit frame]
 J -->|Continue| E
 J -->|Finished| K[Final edit]
```

[Run the three-scene example](START.md) · [See the film manifest](examples/film.json) · [Explore camera blocking](DIRECTOR.md)

**Scope.** Your assistant turns prose into a film plan. The local tools compile the plan and render rehearsal guides. You generate the final shots in your chosen video service and assemble them in an editor. Seedance 2.5 is the primary workflow; other video platform choices tailor the same directing brief without connecting to their APIs.

> A train should arrive. Instead, someone knocks from inside the locked station.

**AI Video Director** is an independent, open-source preproduction toolkit for reference-driven AI filmmaking, optimized for **Seedance 2.5** and adaptable to other video generators. Start with a still or a rehearsal clip. Decide when the audience sees the lantern, when they see her face, and what stays off screen. Render that timing into a guide before asking the model to perform the scene.

| 01 · FRAME | 02 · DIRECT | 03 · REVIEW |
| --- | --- | --- |
| Plan crops and camera cues in seconds | Assign one job to each visual reference | Inspect the first, middle and last frame of every shot |
| MP4 · H.264 | Prompt + numbered inputs | Contact sheet + cut list + ZIP |

## Try the 12-second scene

Open **index.html** locally for an interactive English/Turkish demo, shot selector, copyable prompt, FAQ and scene direction calculator. Switch to English with **EN**. No server or account needed. The demo shows a silent storyboard rendered from one generated still. The final performance and sound are directions for a model.

| Time | Frame | What changes |
| --- | --- | --- |
| 00–04 | Wide | A headlight draws the eye down the wet tracks. |
| 04–07 | Insert | The lantern fills the frame as the train sound dies. |
| 07–12 | Close | Two knocks come from behind her. Cut before she turns. |

![Nine frames in three rows showing the wide shot, lantern and profile](docs/frames.jpg)

## Optional local scene builder

From the full source archive run `setup.cmd` on Windows or `sh setup.sh` on macOS/Linux. [Setup guide](START.md#setup--kurulum). For manual installation:

Install Python 3.10+, [FFmpeg](https://ffmpeg.org/download.html) with libx264 and ffprobe on PATH. Run from the extracted repository in a fresh virtual environment.

```sh
python -m pip install -r requirements.txt
python avd.py
```

Open **build/take-01/guide.qc.jpg**. Read each row left to right. At 24 fps the cuts occur at frames 96 and 168, with 288 total frames. Review **guide.cuts.json** for exact boundaries. Extract **scene.zip** and attach only the two media files in order.

1. **guide.mp4** controls framing and timing.
2. **platform.jpg** anchors the face, wardrobe, prop and location.
3. Paste [the prompt](demo/prompt.txt) and bind references using the service's own controls. Review duration and cost before generating.
4. Keep [handoff.md](demo/handoff.md) with the approved output. Record differences before designing the next shot.

## Make it yours

Copy **demo/** to **private/scene01/**. Replace the image, update the prompt and handoff, and edit [plan.json](demo/plan.json). Use trusted local media with simple filenames in the same directory. Review the contents before sharing. A fresh output folder prevents accidental replacement.

```sh
python avd.py private/scene01/plan.json --out build/scene01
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

## Scene direction vs. usable footage

A passenger gets into the back seat. “Close the door” leaves the door unspecified. If the prompt says “Keep the front door shut. The guard closes the rear door the passenger used” and the guide agrees, closing the front door is a video error. The prompt can pass even if the take needs a reshoot. [How to score both](BENCHMARK.md).

## FAQ

<details>
<summary>Does it generate the final film?</summary>

It renders the framing guide, contact sheet and upload ZIP. You start the final generation in the service you choose.

</details>

<details>
<summary>Can I use Flow, HappyWan, Wan, Kling or another video generator?</summary>

Yes, use the same directing method and adapt the prompt, clip length and reference inputs to your chosen platform. The workflow is not an API integration. Flow has been tried manually; HappyWan / Wan compatibility has been reported, but other targets still need systematic validation.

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
<summary>Does 8/10 mean eight finished videos?</summary>

No. We review how the plan, prompt and references guided the scene, not how polished the render looks. A model error still matters when deciding whether to use the footage.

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
