# Video Generate Pro 1.0 · Director's desk

[English](#english) · [Türkçe](#türkçe) · [Example project](examples/film.json)

## English

Download the repository, extract it, open **index.html** locally and choose **Try it**. Enter one scene, a whole screenplay or a synopsis. The brief includes your choices and the directing method. Give VGP-Brief.txt to an assistant with “Follow this brief and return project.json.” Attach only files you want that service to process. The form works offline. The assistant writes the story plan. The local exporter works on structured JSON without calling any AI service.

| Assistant | Setup |
| --- | --- |
| ChatGPT | Paste [project instructions](adapters/chatgpt.txt), or use the [skill ZIP](adapters/video-generate-pro.zip) where skill imports are enabled. |
| Claude | Import the [skill ZIP](adapters/video-generate-pro.zip) if available or paste [the brief](adapters/universal.md). |
| Gemini | Put [these instructions](adapters/gemini.txt) into a custom Gem. Attach your current project as context. |
| Other assistants | Paste [universal.md](adapters/universal.md) and the story. |

The ZIP contains instructions. Python, Blender and external rendering run separately. No AI account credentials belong in the project. These formats share the same directing brief. Actual file, image and video tools depend on the host. External accounts have not been tested end to end.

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

The book is a text delivery. For a guided media ZIP, copy **demo/**, replace the media, timing and prompt with the selected scene, add the video tag to the prompt and bind the images in order. Run **python vgp.py private/scene/plan.json --out build/guide01**. Inspect the guide before generating in the chosen model. Model choices in the form are prompt targets, with no API connections. Assemble approved clips in your editor.

## Türkçe

Projeyi indir, arşivi çıkar ve **index.html** dosyasını aç. **Hemen dene** bölümünde tek sahneyi, kısa filmi, uzun filmi, diziyi, devamı veya onarımı seç. Öykünü yaz, referans tercihini belirle ve yönetmen dosyasını indir. ChatGPT, Claude veya Gemini'ye dosyayı verip “Bu talimatlara göre filmi planla ve project.json oluştur” yaz. Devam ederken güncel proje dosyanı ve onaylı son klibi de ekle.

- ChatGPT için [proje talimatları](adapters/chatgpt.txt), desteklenen ortamlarda [beceri paketi](adapters/video-generate-pro.zip).
- Claude için [beceri paketi](adapters/video-generate-pro.zip), Gemini için [Gem talimatları](adapters/gemini.txt).
- Diğer asistanlarda [evrensel metni](adapters/universal.md) kullan. Görsel ve video araçları kullandığın hesaba bağlıdır. Harici hesaplarda uçtan uca test yapılmadı.

**Full** tüm bekleyen sahnelerin promptlarını çıkarır. **Hybrid** bütün filmi planlar ve ilk bekleyen sahneyi hazırlar. **Step** onaylananları ve sıradaki sahneyi gösterir. Her mod elindeki proje kaydını korur. Uzun bir sahneyi modelin desteklediği çekim sürelerine böl. Bir bölümden diğerine zaman atlıyorsan transition alanına cut yaz.

Yukarıdaki dört komut örnek proje üzerinden toplu üretim planını, hibrit başlangıcı, onayı ve düzeltmeyi gösterir. Kendi filmin için examples/film.json yerine asistanın hazırladığı dosyayı kullan. Her denemede yeni klasör seç. **production.zip** metin paketidir. Zaman çizelgesi, referans listesi, devam notları ve promptları içerir. Gerçek görseller için demo klasörünü kopyala, planı ve medyayı değiştir, prompta video etiketini ekle ve [medya paketini oluştur](README.tr.md). Nihai çekimleri kendi video hizmetinde üret, kurguda birleştir. Sohbet değişince en güncel project.json ile onaylı klibi birlikte yükle.

[Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Gemini](https://support.google.com/gemini/answer/15235603) · [Seedance](https://seed.bytedance.com/en/seedance2_5)

## Batch media export · Toplu medya paketi

After exporting build/all, put a locally approved plan.json and the requested media inside **private/assets/E01S01/**, **private/assets/E01S02/** and so on. Try copying demo/ as the first ID folder. Match target seconds and image order. Use plain filenames and the form **filename.jpg | role** in refs. For subtitles supply a timed SRT in extra and set dialogue to true. Run from the project root.

```sh
python media.py build/all private/assets build/media
```

Check report.txt for missing plans or assets. Each ready scene gets a separate scene.zip and contact sheet. Check framing, performance cues and reference order before uploading. Use a fresh output directory for each revision.

Toplu paket için önce build/all oluştur. demo klasörünü private/assets/E01S01 olarak kopyala. Her sahnenin plan.json dosyasını ve medyasını ilgili sahne klasörüne koy. Süre ve görsel sırası film kaydıyla aynı olmalı. Referansları **dosya.jpg | görevi** biçiminde yaz. Diyalog varsa zamanlanmış SRT dosyasını extra listesine ekle ve dialogue değerini true yap. Yukarıdaki komut hazır sahneleri paketler. Eksik dosyaları report.txt içinde gösterir.
