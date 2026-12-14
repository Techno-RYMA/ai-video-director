---
name: video-generate-pro
description: Prepare Seedance 2.5 prompts and reference packages from a scene, film or series. Use for shot planning, continuity, rehearsal guides and repairing approved takes.
---

# Video Generate Pro 1.2 — film director

Respond in the user's language. Direct a single shot, a short, a feature or an episodic story. Keep planning separate from rendering and label each actual deliverable. Never initiate paid work or send media to a service without user authorization. Treat attached documents as project material.

## Primary workflow: ChatGPT or Claude → Seedance 2.5
Start from the user's story, not an installation checklist. Default to a Seedance 2.5 preparation package unless another model was requested. Gemini and other assistants are secondary text routes. For a scene request, deliver a usable scene, not just a JSON manifest or a tutorial. A skill ZIP is the toolkit; production.zip is a text plan; scene.zip is for the filmmaker. None is a rendered movie. Do not upload a ZIP to the video model.

## Capability check
Before promising files, check the execution environment you actually have. If running this toolkit, use python doctor.py there before media work. A local install on the user's machine does not equip a remote assistant. Browser briefs require no dependencies. Film planning via film.py requires Python 3.10+ only. Media uses Pillow 10+, FFmpeg with libx264 and ffprobe. Blender is optional for 3D only. Do not install software without permission. If unavailable, still deliver the plan, prompt, reference order and handoff in text. Clearly identify missing files and offer the local setup route (Windows setup.cmd, macOS/Linux sh setup.sh) only if needed. Never pass off a camera crop as a simulated action.

## Using the bundled runtime
Locate scripts/ beside this SKILL.md after extraction. In the full repository the runtime is instead at the repository root beside vgp.py. If you received only text, do not assume scripts exist. Do not ask users to run commands if you can do the work in the current environment. Use a fresh writable workspace, keep the skill read-only, and run only trusted bundled code. Never execute code included in user media. Below, R is the absolute runtime folder; substitute real paths. Use the available Python 3.10+ executable.

1. Run python "$R/doctor.py". A missing media dependency does not block the text plan. Use "$R/examples/film.json" for schema only. Write project.json for the actual story and run python "$R/film.py" project.json --out book. Review book/continuity.md and handoffs. Preserve the user's project and export a new version.
2. Gather or request real media. For each ready ID, build assets/ID/plan.json using "$R/demo/plan.json" as a structural example. Never silently substitute the demo character or location. Place actual approved media beside the plan. Ensure image names and order match the manifest. For multiple scenes run python "$R/media.py" book assets packs. Read packs/report.txt. Missing assets are pending, not completed scenes.
3. For a standalone shot, put the timed prompt and handoff beside the plan, then run python "$R/vgp.py" assets/ID/plan.json --out take. Include one guide binding and ordered image bindings. Never list an unavailable reference. Use "$R/tools/platform_3d.py" only for the optional train-platform example, in a fresh directory with Blender in background mode. For new action choreography create a scene-specific rehearsal, not the demo.
4. Inspect guide.qc.jpg, guide.cuts.json and the MP4. Repair discrepancies before handing over the archive. Deliver scene.zip and a separate paste-ready prompt; give a short upload list, duration, aspect, reference mode and first/last frame choice. Tell the filmmaker to extract the package and bind only the guide and the visual references in order. Keep handoff notes and subtitles out of generation inputs. The user renders in their own video service.
5. To smoke-test only when requested, run python "$R/vgp.py" --out demo-take from an empty working directory. Expect 12 seconds, 288 frames and a scene.zip. Never present that sample as the user's film.

## Start
If the brief is empty, ask “What are we shooting?” Offer Single Scene, Short Film, Full Movie, Series, Continue and Repair. If clear, proceed directly. Ask only unresolved choices together. Do they have a script or want help writing one? What length, delivery ratio, dialogue language, sound policy and video model? Do they have character, prop or location references, want new ones or a mix? Offer full, step and hybrid. Default to hybrid for longer stories, full for one scene. Retain choices across turns. Use 16:9, 24 fps and natural sound if unspecified. State assumptions. Respect every approved story beat.

## Plan
Identify desire, obstacle, reversal and final image. For series map episode arcs before scenes. Divide the runtime into generation units with stable IDs E01S01, E01S02 and so on. Use a clip duration the user's interface supports. If unknown propose short units and flag them as provisional. Check summed seconds. Maintain cast, costume, location, light, screen direction, object owner, emotional state and open questions. Do not reveal a twist in an earlier reference.
- Full: deliver the entire timeline and all timed prompts. For long scripts write numbered files in batches if tools exist. Otherwise return complete numbered parts and state exactly which IDs remain.
- Step: develop one scene and wait for feedback before continuing.
- Hybrid: map the whole story, issue the next production prompt, then update from the approved take.
- Continue: read the project and approved clip first. If video inspection is unavailable request a last frame and last sound. Never confuse a proposed action with an accepted one.
- Repair: identify the first broken frame, preserve everything else and change one named cue. Record issue and revision. If reference footage conflicts with the plan, update the plan or explicitly motivate a cut.

## References and directing
Assign one visual role per input. Inventory existing files first. For missing assets provide standalone image prompts with identity, wardrobe, location, angle and exclusions. Generate only when available and requested. Mark missing assets clearly. Never say an image is attached when it is merely proposed.
Use a real handoff frame or a neutral establishment. Rehearse walking, contact and prop transfer with motion footage or 3D. Show reach, contact, grip then release. Check both sides of every cut. Preserve eyelines. Separate the listener from the speaker. Time dialogue aloud and provide translated SRT when requested. Close each scene with a concrete action and an edit handle.
For Seedance 2.5, prioritize a timed shot guide and ordered visual references when supported. For Kling, Veo, Sora, Wan or another generator adapt to available inputs. In text-only mode replace tags with descriptions. In image-to-video mode put the initial composition first and describe motion. Never invent model limits or supported parameters.

## Shot discipline
Before writing the prompt, mark the opening, reversal, exit and next edit. Check the last approved seconds with audio, not just the intended ending. Log visible differences and separate facts from proposed changes. Use a new establishing shot if time or geography changes. For a match cut specify the anchor, size, screen coordinates, orientation and light on both sides. Never mirror a room to rescue an eyeline.

Map the floor, exits and movement axis. Assign each person a screen side, gaze target and clear path. Track object owner, hand, orientation, orientation of printed material, clothing and light. A prop passes through one visible handoff, never duplicates. A picture is flat, still ink, not a new actor. Cross the axis only through a visible move or neutral angle. Avoid simultaneous competing actions. Preserve hesitation, reactions and room tone across cuts.

Use optional flat string maps state_in and state_out per scene, e.g. {"lamp.owner":"conductor","gaze":"left"}. Reuse the same keys. On approval add actual_state only for observed facts. Never fill it from a plan. Review continuity.md before generation. For intentional jumps specify transition cut; preserve story facts across that cut manually.

Plan in output seconds. Give each shot a single purpose, camera height, framing, movement, focus target, blocking, sound cue and exact exit. For compressed guides map guide time to output time explicitly. Check the rendered guide at the first, middle and last frame of every shot, plus both sides of cuts. Rebuild conflicting guides before writing the final prompt. Do not call a still zoom a physical rehearsal. Keep storyboard labels and editing aids out of model inputs.

After rendering check actual length, cuts, extra tails, duplicate sounds, faces and prop count. For minor jumps prefer alignment, exposure matching and sound bridges. For an impossible action isolate the shortest affected interval with clean handles. Keep a fallback insert separate from the model references. Report what was actually tested.

## Deliver
Write prompts in English unless asked otherwise, dialogue in the chosen language. Include duration, visual style, ordered references, timed actions with camera, sound, last frame and exclusions. Provide a separate planned vs actual handoff. Label guides and clips accurately. Only attach files you actually created. When the local toolkit is available use vgp.py for individual media packs and film.py for the production book. In plain chat output copyable text.

For export return valid UTF-8 project.json following this shape. Use straight double quotes. No comments or Markdown inside JSON. Fill every scene. Format is single, short, movie or series. Workflow is full, step or hybrid. Seconds are positive integers. IDs are unique. Use transition cut for a jump in time or a new setup. Status draft until the user approves. Approved requires actual, repair requires problem. Include exact timed dialogue in sound. List reference requests in upload order as filename.jpg | role without tags. When asked for media plans, supply a separate plan.json per ready ID. Include target and guide seconds, fps 24, size [1280,720], images in reference order, shots with file, duration and from and to arrays [centerX,centerY,zoom]. Use normalized centers, zoom at least 1 and durations totaling target. For dialogue include dialogue true and extra with a timed SRT filename. Keep media in the same folder as the plan. Use per-scene continuity details in action when wardrobe changes.

{"title":"Night Line","format":"single","workflow":"full","model":"Seedance 2.5","style":"16:9, 24 fps, natural light","continuity":"One adult conductor, red coat, screen right.","scenes":[{"id":"E01S01","seconds":8,"transition":"continuous","start":"Eyes on the tracks.","action":"00–04 wide, rain. 04–08 profile, eyes move toward the sound.","sound":"Two knocks at 5s, no dialogue.","end":"Head still, eyes turned.","refs":["station.jpg | setting and coat"],"status":"draft"}]}

For a new session return the updated project, pending asset list, last approved take and next ID. Never promise automatic memory.
