# AI Video Director 1.2 · Director's desk

[English](#english) · [Türkçe](#türkçe) · [Example project](examples/film.json)

## English

Start with [one ZIP](https://github.com/Techno-RYMA/ai-video-director/raw/refs/heads/main/adapters/ai-video-director.zip) for ChatGPT or Claude. Import it as a skill where available, or ask a file-capable assistant to extract it and follow SKILL.md. Describe the shot and request a Seedance 2.5 package. Keep the returned project.json and the last approved clip for the next session.

**Other video targets:** Seedance 2.5 is the default, not a requirement. Name Google Flow / Veo, HappyWan / Wan, Kling, Sora or your preferred generator in your brief. Ask the assistant to adapt timing, prompt syntax and references to the inputs actually supported by that service. See the compatibility notes in [README.md](README.md).

**Optional form:** Download the full repository, extract it, open **index.html** locally and choose **Try it**. Enter one scene, a whole screenplay or a synopsis. The brief includes your choices and the directing method. Give AVD-Brief.txt to an assistant with “Follow this brief and return project.json.” Attach only files you want that service to process. The form works offline. The assistant writes the story plan. The local exporter works on structured JSON without calling any AI service.

| Assistant | Setup |
| --- | --- |
| ChatGPT | Paste [project instructions](adapters/chatgpt.txt), or use the [skill ZIP](adapters/ai-video-director.zip) where skill imports are enabled. |
| Claude | Import the [skill ZIP](adapters/ai-video-director.zip) if available or paste [the brief](adapters/universal.md). |
| Gemini | Put [these instructions](adapters/gemini.txt) into a custom Gem. Attach your current project as context. |
| Other assistants | Paste [universal.md](adapters/universal.md) and the story. |

The ZIP includes SKILL.md, a license and scripts/ with the Python tools, sample film, platform image, test scene and optional Blender example. In a writable folder run `python /path/to/ai-video-director/scripts/doctor.py` then `python /path/to/ai-video-director/scripts/avd.py --out demo-take` for the packaged sample. The HTML form and local installers belong to the full repository only. Python, FFmpeg and Blender are not bundled. No AI account credentials belong in the project. These formats share the same directing brief. Actual file, image and video tools depend on the host. External accounts have not been tested end to end.

### Six jobs, three workflows

Single uses one unit. Short and Movie cover connected units. Series uses episode IDs. Continue and Repair update the existing format. A scene ID denotes a generation unit, so split a long dramatic scene into multiple units for the available clip length.

| Workflow | Production book | Prompt files |
| --- | --- | --- |
| full | Whole story | Every pending unit |
| hybrid | Whole story | First pending unit |
| step | Approved units and next unit | First pending unit |

The exported JSON retains all supplied scenes. Step mode can begin with one, then grow. Reference requests are listed for the entire manifest. The assistant can propose missing assets or produce them when supported. Verify every file before binding it.

### Try a complete run

From the extracted folder with Python 3.10+, run these commands in order. Each output directory must be fresh. The example approval is simulated.

```sh
python film.py examples/film.json --mode full --out build/all
python film.py examples/film.json --out build/start
python film.py build/start/project.json --review E01S01 approved "Profile held. Lantern still in right hand." --out build/next
python film.py build/next/project.json --review E01S02 repair "At 4s the ticket changes color. Keep the paper ivory." --out build/revision
```

Open **production.zip**. Use book.md for story order, timeline.csv for timecodes, references.md for requested media and the scene folders for timed prompts and handoff notes. Replace the example with your own project.json. Save the latest project with your approved files. For an episode change set transition to cut. Continuous scenes inherit the actual prior exit. Check the intended movement against it. Recheck downstream approvals manually when revising a prior scene.

The book is a text delivery. For a guided media ZIP, copy **demo/**, replace the media, timing and prompt with the selected scene, add the video tag to the prompt and bind the images in order. Run **python avd.py private/scene/plan.json --out build/guide01**. Inspect the guide before generating in the chosen model. Model choices in the form are prompt targets, with no API connections. Assemble approved clips in your editor.

## Türkçe

Önce ChatGPT veya Claude için [tek ZIP’i indir](https://github.com/Techno-RYMA/ai-video-director/raw/refs/heads/main/adapters/ai-video-director.zip). Destekleniyorsa beceri olarak içe aktar. Dosya açabilen bir asistana “Arşivi aç, SKILL.md’yi takip et. Anlatacağım sahneyi Seedance 2.5 için hazırla” diyebilirsin. Betikler, örnek film planı ve örnek medya scripts/ içindedir. ZIP’i eklemek tek başına kod çalıştırma yetkisi vermez.

**Diğer video hedefleri:** Seedance 2.5 varsayılandır, zorunlu değildir. Talebinde Google Flow / Veo, HappyWan / Wan, Kling, Sora veya tercih ettiğin üreticiyi belirt. Asistan promptu, süreyi ve referansları seçilen hizmetin desteklediği girdi türlerine uyarlasın. [Uyumluluk notları](README.tr.md).

**Alternatif form:** Tam kaynak arşivini indir, arşivi çıkar ve **index.html** dosyasını aç. **Hemen dene** bölümünde tek sahneyi, kısa filmi, uzun filmi, diziyi, devamı veya onarımı seç. Öykünü yaz, referans tercihini belirle ve yönetmen dosyasını indir. ChatGPT, Claude veya Gemini'ye dosyayı verip “Bu talimatlara göre filmi planla ve project.json oluştur” yaz. Devam ederken güncel proje dosyanı ve onaylı son klibi de ekle.

- ChatGPT için [proje talimatları](adapters/chatgpt.txt), desteklenen ortamlarda [beceri paketi](adapters/ai-video-director.zip).
- Claude için [beceri paketi](adapters/ai-video-director.zip), Gemini için [Gem talimatları](adapters/gemini.txt).
- Diğer asistanlarda [evrensel metni](adapters/universal.md) kullan. Görsel ve video araçları kullandığın hesaba bağlıdır. Harici hesaplarda uçtan uca test yapılmadı.

**Full** tüm bekleyen sahnelerin promptlarını çıkarır. **Hybrid** bütün filmi planlar ve ilk bekleyen sahneyi hazırlar. **Step** onaylananları ve sıradaki sahneyi gösterir. Her mod elindeki proje kaydını korur. Uzun bir sahneyi modelin desteklediği çekim sürelerine böl. Bir bölümden diğerine zaman atlıyorsan transition alanına cut yaz.

İngilizce bölümündeki dört komut örnek proje üzerinden toplu üretim planını, hibrit başlangıcı, onayı ve düzeltmeyi gösterir. Kendi filmin için examples/film.json yerine asistanın hazırladığı dosyayı kullan. Her denemede yeni klasör seç. **production.zip** metin paketidir. Zaman çizelgesi, referans listesi, devam notları ve promptları içerir. Gerçek görseller için demo klasörünü kopyala, planı ve medyayı değiştir, prompta video etiketini ekle ve [medya paketini oluştur](README.tr.md). Nihai çekimleri kendi video hizmetinde üret, kurguda birleştir. Sohbet değişince en güncel project.json ile onaylı klibi birlikte yükle.

[Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Gemini](https://support.google.com/gemini/answer/15235603) · [Seedance](https://seed.bytedance.com/en/seedance2_5)

## Setup · Kurulum

**İsteğe bağlı tarayıcı formu:** Beceri ZIP’i yerine tam kaynak arşivini çıkar, index.html aç. Python, Blender veya API anahtarı gerekmez. AVD-Brief.txt talimat içerir, programları yüklemez. Asistanın dosya çalıştırma imkânı varsa kendi ortamını kontrol etsin. Metinle sınırlıysa plan ve prompt alabilirsin, gerçek MP4 veya ZIP için uygun ortam gerekir.

**Kendi bilgisayarında:** Önce tam kaynak ZIP'i tamamen çıkar. Windows’ta setup.cmd dosyasını çift tıkla. Y onaylar, N reddeder. Python 3.10+ yoksa WinGet mevcut olduğunda Python 3.12 kurulumunu önerir. Sistem paketleri sonrası pencereyi kapatıp setup.cmd dosyasını yeniden aç. Sanal ortam ve Pillow için ayrıca izin ister. FFmpeg testi başarısızsa WinGet üzerinden Gyan.FFmpeg önerir. WinGet yoksa veya paket bulunamıyorsa aşağıdaki bağlantıları kullan. macOS/Linux’ta proje dizininde sh setup.sh çalıştır; Python ve FFmpeg sistem kurulumu manueldir. Debian/Ubuntu'da gerekirse python3-venv paketini kur. Blender yalnızca isteğe bağlı 3D örneği içindir.

**Optional browser form:** Extract the full source archive (not the skill ZIP) and open index.html. No local Python or API key needed. An assistant with execution tools can check its own environment. Text-only assistants cannot render MP4 files or build actual ZIP archives.

**Local render:** Extract the full source archive. Windows: run setup.cmd. It asks before creating .venv or installing Pillow. For missing system tools it can offer Python 3.12 and Gyan.FFmpeg through WinGet. Inspect package details before approving. Reopen setup.cmd after each system install. Without WinGet, use the manual links below. macOS/Linux: run sh setup.sh; install Python and FFmpeg separately. Debian/Ubuntu may need python3-venv. Installation may need internet and system permissions; no administrator account is required just to open the form.

| Goal / Amaç | Windows | macOS / Linux |
|---|---|---|
| Check only / Sadece kontrol | `.venv\\Scripts\\python.exe doctor.py` | `.venv/bin/python doctor.py` |
| Demo | `.venv\\Scripts\\python.exe avd.py` | `.venv/bin/python avd.py` |

[Python 3.10+](https://www.python.org/downloads/) · [FFmpeg with ffprobe and libx264](https://ffmpeg.org/download.html) · [Blender (optional 3D)](https://www.blender.org/download/)

For the command examples in this guide, use the same Python interpreter as above instead of plain python. The read-only doctor checks the current environment, not a remote assistant. It verifies a one-frame H.264 encode. Blender detection only checks PATH. If 3D is needed, launch the script in Blender, not ordinary Python.

## Batch media export · Toplu medya paketi

After exporting build/all, put a locally approved plan.json and the requested media inside **private/assets/E01S01/**, **private/assets/E01S02/** and so on. Try copying demo/ as the first ID folder. Match target seconds and image order. Use plain filenames and the form **filename.jpg | role** in refs. For subtitles supply a timed SRT in extra and set dialogue to true. Run from the project root.

```sh
python media.py build/all private/assets build/media
```

Check report.txt for missing plans or assets. Each ready scene gets a separate scene.zip and contact sheet. Check framing, performance cues and reference order before uploading. Use a fresh output directory for each revision.

Toplu paket için önce build/all oluştur. demo klasörünü private/assets/E01S01 olarak kopyala. Her sahnenin plan.json dosyasını ve medyasını ilgili sahne klasörüne koy. Süre ve görsel sırası film kaydıyla aynı olmalı. Referansları **dosya.jpg | görevi** biçiminde yaz. Diyalog varsa zamanlanmış SRT dosyasını extra listesine ekle ve dialogue değerini true yap. Yukarıdaki komut hazır sahneleri paketler. Eksik dosyaları report.txt içinde gösterir.

## 1.2 — Continuity and web

**Browser.** Save project exports a AVD-draft.json with form choices and text. Open project restores a draft or loads a project.json manifest into Continue. Continue and Repair include the loaded manifest in the exported brief. Other formats exclude it. Review the brief before sharing; media is never embedded. Use film.py with project.json, not AVD-draft.json.

**Checks.** See examples/film.json for optional state_out → state_in maps. Match stable keys and string values exactly. On approval record actual_state manually in the new project.json; a new review clears obsolete observations. Open continuity.md in production.zip. Differences and unknown incoming fields are advisory, not computer vision. A cut skips this comparison. With step or hybrid, --review E01S02 repair "note" targets that scene even when earlier drafts remain.

**GitHub Pages.** Publish only a clean public repository. Settings → Pages → Deploy from a branch → main → / (root) → Save. The page uses relative URLs and runs without a server backend. Keep drafts, assets and exports out of the public repository. To check the form logic locally run node tests/studio.cjs with Node 20+; rebuild adapters and the embedded brief with python tools/adapters.py.

**Türkçe.** Projeyi kaydet formu AVD-draft.json olarak indirir. Proje aç taslağı geri yükler veya project.json dosyasını Devam modunda açar. Devam ve Düzeltme modlarında yüklediğin plan yönetmen dosyasına dahil olur; yeni filmde dahil olmaz. Medya dosyalarını ayrıca sakla. Python için taslağı değil project.json kullan.

Örnekteki state_out ve state_in alanlarını aynı anahtarlarla doldur. Onaydan sonra yeni project.json içine gerçekten gördüğün durumları actual_state olarak yaz. Yeni değerlendirme eski gözlemleri temizler. production.zip içindeki continuity.md çelişkileri listeler; videoyu kendi başına analiz etmez. Bilinçli kesmelerde transition: cut kullan. GitHub Pages için yalnızca herkese açık dosyaların olduğu depoda Settings → Pages → Deploy from a branch → main → / (root) → Save seç.
