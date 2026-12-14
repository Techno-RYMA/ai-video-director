# Video Generate Pro · Director’s desk

Use this brief with a writing assistant, a storyboard artist or your own shot list. Keep one folder per scene. The example is self-contained and does not need a particular AI account.

## Reusable directing brief

> Read my approved scene, available references and last accepted clip. State the last visible action and last audible cue, naming anything you cannot verify. Separate approved story facts from proposals. Decide the opening, change, exit and next cut. Track the lens axis, actor positions, gaze, prop ownership, wardrobe, light and sound across each cut. Give each input one job. Write a plan matching demo/plan.json, a numbered reference list and a handoff note. Use motion footage for complex contact. Inspect the rendered guide before writing the final prompt. Supply timed actions, sound cues and exact dialogue. Never claim that an unrendered shot has happened or submit a paid generation.

## The Last Signal · rehearsal

A platform worker expects a train. A sound behind her redirects the audience. Keep the light distant. The worker stays on the right of frame looking left. The lantern never changes hands. Let the audience hear the visitor without showing one.

1. **Opening.** Choose a real first frame when continuing a physical action. For a time jump, match one object or reset geography with a wide.
2. **Reference roles.** Video controls timing. A portrait controls identity. A costume frame controls wardrobe. A location plate controls architecture. Reject conflicting cues before upload.
3. **Action.** Write one visible change per beat. For a handoff, show the receiver touching and gripping before the giver releases. Keep the object visible on both sides of the cut.
4. **Performance.** Decide who listens. Give the listener a breath or glance. Budget time to say each line aloud. Leave the end clear for the next edit.
5. **Review.** Inspect the cut sheet, then the actual clip with sound. Check the frames on both sides of each cut. Record the first failure and alter one variable per revision.
6. **Handoff.** Record approved filename, timecode, last line, prop owner, direction, light, next cue and open questions. Start a fresh project with an empty brief.

## Optional Blender rehearsal

Run from a new empty folder with an absolute path to the script. Blender is optional. The script creates its own scene in background mode, six PNGs and a keyed .blend file in angles/. The actor proxy stays still. The camera moves. Use the two views per row to check the cut.

```sh
blender -b -P /absolute/path/to/tools/platform_3d.py
```

![Blender blocking, start and end of three setups](docs/blocking.jpg)

## Türkçe yönetmen notu

Onaylı son klibi ve devam kartını birlikte incele. Açılış, dönüş, çıkış ve sonraki kesmeyi yaz. Yüz, kıyafet, mekân ve zamanlamayı hangi dosyanın yöneteceğini belirle. Eşya el değiştiriyorsa önce bakış, uzanma, temas, kavrama ve bırakmayı prova et. Ekran sağını oyuncunun sağıyla karıştırma. İki kesme arasındaki bakış hedefini, ışığı ve sesi kontrol et.

Blender için yeni ve boş bir klasör aç. Yukarıdaki komutta betiğin tam yolunu kullan. angles klasöründe altı PNG ve kamera hareketi anahtarlanmış bir Blender sahnesi oluşur. Figür sabittir. Üretimin ardından gerçek son kareyi, son sesi ve bir sonraki planın başlangıcını devam notuna işle.
