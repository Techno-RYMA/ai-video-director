# AI Video Director — Hikâyenden Filmine 🎬

### ChatGPT ve Claude ile yapay zekâ film yönetmenliği — Seedance 2.5 odaklı, farklı video modellerine uyarlanabilir

**Sen sahneyi anlat. Asistan çekimi yönetsin. Son videoyu Seedance 2.5, Google Flow / Veo, HappyWan / Wan, Kling, Sora veya tercih ettiğin video üretim aracında üret.**

**Tek yönetmenlik yöntemi, birden fazla video platformu.** Seedance 2.5 öncelikli referanslı üretim akışımızdır. Sahne planlama, hareket provası, zamanlı prompt ve devamlılık yöntemi diğer platformlara da uyarlanabilir.

> **10’da 8 başarılı yönlendirme** — Ekibimizin 10 video denemesindeki gözlemine göre sahne planı, prompt ve referanslar 8 denemede istenen sonuca ulaşmada etkili oldu. Bu, her 10 videodan 8’inin hazır çıkacağı garantisi değil.
>
> Beceri, sahnenin nasıl çekileceğini tarif eder; görüntü kalitesini artırmaz. Planlama hataları, eksik talimatlar ve çelişkili referanslar yönlendirme puanını düşürür. Modelin açık bir talimatı uygulamaması bu puana yansımaz; videoyu ayrıca değerlendiririz. [Değerlendirme yöntemi](BENCHMARK.md)

[**Beceri paketini indir · ZIP**](https://github.com/Techno-RYMA/ai-video-director/raw/refs/heads/main/adapters/ai-video-director.zip) · [Web sitesi](https://techno-ryma.github.io/ai-video-director/) · [Sürüm](https://github.com/Techno-RYMA/ai-video-director/releases/tag/v1.2.0) · [English](README.md) · [Kullanım rehberi](START.md#türkçe) · [Örnek kadraj videosu](docs/demo.mp4)

[![Version](https://img.shields.io/badge/version-1.2-ff7846)](START.md) [![MIT](https://img.shields.io/badge/license-MIT-098b80)](LICENSE) [![Scene check](https://github.com/Techno-RYMA/ai-video-director/actions/workflows/test.yml/badge.svg)](https://github.com/Techno-RYMA/ai-video-director/actions/workflows/test.yml)

1. **ChatGPT veya Claude:** Beceri içe aktarma varsa ZIP’i yükle. Sohbet arşiv açabiliyorsa dosyayı ekleyip aşağıdaki örneği gönder. Yalnızca metin destekleniyorsa [ChatGPT talimatını](adapters/chatgpt.txt) veya [ortak talimatı](adapters/universal.md) kopyala.
2. **Hikâyeni anlat.** Varsa karakter, mekân, eşya görsellerini ve onaylı son çekimi ekle. Asistan planı, zamanlı promptu ve referans sırasını hazırlar. Kod ve medya araçları uygunsa kadraj videosunu ve sahne ZIP’ini de oluşturur.
3. **Seçtiğin video hizmetinde üret.** Asistanın verdiği `scene.zip` dosyasını aç. Üretim modunun desteklediği rehber videoyu ve görselleri bağla, uyarlanmış promptu yapıştır. Sonucu asistana geri ver; onaylı kareden devam et veya hatayı düzelt.

> Paketteki SKILL.md’yi oku. Yağmurlu bir peronda tren bekleyen görevli, kilitli odadan iki vuruş duyuyor. Kim olduğunu göstermeden kes. Seedance 2.5 için 12 saniyelik tek sahne hazırla. Örnek peron görselini kullan. Ortamın uygunsa sahne ZIP’ini ve ayrı promptu teslim et.

**Başlamak için bilgisayarına kurulum gerekmez.** ZIP’te yönetmen talimatları, Python betikleri, Blender örneği ve deneme dosyaları var. Programların kendisi yok. Dosya çalıştıramayan asistan yalnızca metin hazırlayabilir. [Gemini](adapters/gemini.txt) ek bir seçenektir.

![Son Sinyal — yağmurlu peronda bir görevli ve bir fener](demo/platform.jpg)

## Hangi video platformuyla çalışır?

| Hedef | AI Video Director ile kullanım | Deneyim |
| --- | --- | --- |
| **Seedance 2.5 / Dreamina** | Zamanlı prompt, sıralı görsel referanslar ve desteklendiğinde hareket rehberi | Öncelikli iş akışı |
| **Google Flow / Veo** | Aynı planı mevcut video ve görsel referans seçeneklerine uyarla | Garson ve araç anahtarı sahnelerinde olumlu manuel denemeler; bir çekime prova çizimi yansıdı |
| **HappyWan / Wan** | Promptu ve referansları seçilen üretim moduna uyarla | Olumlu kullanıcı deneyimi bildirildi; kontrollü ölçüm henüz yok |
| **Kling, Sora ve diğer video üreticileri** | Aynı çekim planını süre, referans sözdizimi ve girdi türüne göre uyarla | Uyarlanabilir hedefler; burada bağımsız olarak doğrulanmadı |

Bir model yalnızca metin veya başlangıç görseli kabul ediyorsa koreografiyi ve zamanlamayı promptta koru, desteklenmeyen referansları çıkar. Prova, hareket ve kadraj rehberidir; nihai görsel stil değildir. Süre ve referans seçenekleri modele ve moda göre değişir. Doğrudan API bağlantısı veya başarı garantisi yoktur.

## Bugün ne çekiyoruz?

| Tek sahne | Kısa film | Uzun film |
| --- | --- | --- |
| Tek hareket ve güçlü bir bitiş | İlk plandan finale bağlanan sahneler | Baştan sona plan ve sıralı promptlar |
| **Dizi** | **Devam** | **Onarım** |
| Bölümler arasında tutarlılık | Onaylı klipten devam | Sorunlu anı tek tek düzelt |

**Alternatif: tarayıcı formu.** [Çevrimiçi aç](https://techno-ryma.github.io/ai-video-director/#studio) veya [kaynak kodu indir](https://github.com/Techno-RYMA/ai-video-director/archive/refs/heads/main.zip), arşivi çıkar ve **index.html → Hemen dene** bölümünü aç. Hikâyeni, diyalog dilini, süreyi ve referans tercihini gir. Yönetmen dosyasını indirip [ChatGPT](adapters/chatgpt.txt), [Claude](https://github.com/Techno-RYMA/ai-video-director/raw/refs/heads/main/adapters/ai-video-director.zip), [Gemini](adapters/gemini.txt) veya [başka bir asistana](adapters/universal.md) ver.

1. **Full** ile tüm bekleyen sahnelerin promptlarını hazırla.
2. **Hybrid** ile filmi baştan sona planla, gerçek çıktıyı kontrol ederek ilerle.
3. **Step** ile tek sahneye odaklan, onayladığında devam et.

Asistan hikâyeni yapılandırır. Yerel araçlar zaman çizelgesini, çekim notlarını, promptları ve kadraj rehberini hazırlar. Son videoları seçtiğin hizmette üretip kurguda birleştirirsin. Seedance 2.5 önceliklidir. Diğer video platformları için de aynı yönetmenlik talimatları uyarlanır; doğrudan servise bağlanmaz.

[Üç sahneli örnek ve kullanım](START.md#türkçe) · [Örnek film planı](examples/film.json) · [Çekim yöntemi](DIRECTOR.md)

> Tren gelmeliydi. Oysa iki tıkırtı kilitli istasyonun içinden geldi.

AI video için sahne hazırlarken yönetmenin üç kararını görünür kıl. Seyirci nereye bakacak? Hangi anda kesilecek? Sonraki planda hangi ayrıntı korunacak?

AI Video Director bu kararları sessiz bir kadraj videosuna, kontrol görseline ve yükleme paketine dönüştürür. Python araçları yerelde çalışır. Son üretimi Dreamina gibi bir hizmette başlatırsın.

## Son Sinyal’i dene

Kaynak klasöründeki **index.html** dosyasını aç. Peron, fener ve bakış düğmeleriyle kesmelere atla. Promptu incele veya kendi ilk deneme oranını hesapla. İnternet ve API anahtarı gerekmez.

| Zaman | Kadraj | Yönetmen kararı |
| --- | --- | --- |
| 00–04 | Genel | Uzak ışık, tren beklentisini kurar. |
| 04–07 | Detay | Fener kadraja girer, ray sesi kesilir. |
| 07–12 | Yakın | Arkadan iki vuruş gelir. Dönmeden keseriz. |

![Her planın ilk, orta ve son karesi](docs/frames.jpg)

Demo tek bir görselin farklı kadrajlarını kullanır. Sesler ve oyuncu hareketleri üretim talimatında yer alır.

## İsteğe bağlı yerel kurulum

Tam kaynak arşivinde Windows için `setup.cmd`, macOS/Linux için `sh setup.sh` kullan. [Kurulum rehberi](START.md#setup--kurulum). Elle kurmak istersen:

Python 3.10 veya üzerini kur. [FFmpeg](https://ffmpeg.org/download.html) paketinde libx264 ve ffprobe bulunduğundan emin ol. Terminalde kaynak klasörünü aç. Windows'ta gerekirse python yerine py kullan.

```sh
python -m pip install -r requirements.txt
python avd.py
```

1. **build/take-01/guide.qc.jpg** dosyasını aç. Her satır bir planın ilk, orta ve son karesidir.
2. **guide.cuts.json** kesme sınırlarını verir. Örnekte 24 fps, 96 ve 168. karelerde kesme, toplam 288 kare var.
3. **scene.zip** dosyasını çıkar. Önce guide.mp4, sonra platform.jpg yükle. [Promptu](demo/prompt.txt) yapıştır ve arayüzde iki medya bağlantısını kontrol et.
4. Süreyi ve hizmetin gösterdiği maliyeti kontrol et. Üretim sonrası [devam notunu](demo/handoff.md) gerçek görüntüye göre güncelle.

## Kendi sahnen

demo klasörünü private/scene01 olarak kopyala. Görseli, promptu, devam notunu ve [planı](demo/plan.json) güncelle. Tüm girdiler planla aynı dizinde olsun. Yalnız paylaşım hakkın olan dosyaları yayımla.

```sh
python avd.py private/scene01/plan.json --out build/scene01
python -m unittest discover -s tests -v
```

- **target** hedef süredir. **guide** prova süresidir. 24 saniyelik sahneyi 12 saniye prova edersen promptta zamanlamanın iki katına çıkacağını belirt.
- **from / to** sırasıyla yatay merkez, dikey merkez ve yakınlık alır. [0.5, 0.5, 1] merkezden tam kadrajdır.
- **duration** planın hedef saniyesidir. Tüm planlar target süresini doldurmalıdır.
- **in / source_duration** video kaynağında başlangıç ve kullanılacak kesitin uzunluğudur. Örneğin 1,5. saniyeden itibaren 4 saniye için 1.5 ve 4 gir.
- **images / tags** dosya ve etiket sırasını belirler. İlk etiket videodur. Konuşmalı sahnelerde dialogue değerini true yap ve extra listesine SRT ekle.
- **--out** her denemede yeni klasör ister. Eski çıktıyı korur.

[Çekim yöntemi ve Blender örneği](DIRECTOR.md) · [Ölçüm yöntemi](BENCHMARK.md)

## Soru cevap

<details>
<summary>AI Video Director filmi kendisi mi üretiyor?</summary>

Kadraj rehberini, kontrol görselini ve yükleme ZIP’ini üretir. Nihai videoyu seçtiğin üretim hizmetinde sen başlatırsın.

</details>

<details>
<summary>Flow, HappyWan, Wan, Kling veya başka bir video üreticiyle kullanabilir miyim?</summary>

Evet, aynı yönetmenlik yöntemini seçtiğin platformun prompt, süre ve referans seçeneklerine uyarla. Flow manuel olarak denendi; HappyWan / Wan için olumlu deneyim bildirildi. Diğer hedefler henüz sistematik olarak ölçülmedi.

</details>

<details>
<summary>Seedance 2.5 ile nasıl kullanırım?</summary>

Çoklu referans destekleyen bir mod seç. Videoyu zamanlama için, görseli kimlik ve mekân için bağla. Etiketleri modelin kendi seçicisinde doğrula. Kullanabildiğin süre ve seçenekleri hesabından kontrol et.

</details>

<details>
<summary>Ücretsiz mi?</summary>

Kod MIT lisanslıdır. Yerel demoda servis kredisi harcanmaz. Harici modellerin ücret ve kullanım koşulları kendilerine aittir.

</details>

<details>
<summary>Yüz neden değişiyor?</summary>

Aynı oyuncuyu gösteren çelişkili kıyafet ve yüzleri ayır. Bir portreye yüz, diğer kareye yalnızca kostüm görevi ver. Çıktıdaki yüzü ayrıca kontrol et.

</details>

<details>
<summary>Hareketli bir plan kullanabilir miyim?</summary>

Evet. Plan dosyasında klibin başlangıç saniyesini ve kaynak süresini yaz. Temas ve yürüyüşü önce gerçek klipte ya da 3B provada kur.

</details>

<details>
<summary>8/10, sekiz videonun kullanılabilir olduğu anlamına mı geliyor?</summary>

Hayır. Yolcu arka koltuğa biniyor. Prompt yalnızca “kapıyı kapat” diyorsa hangi kapının kastedildiği belirsizdir. “Ön kapı kapalı kalır. Koruma, yolcunun bindiği arka kapıyı kapatır” yazdığı ve hareket rehberi de bunu gösterdiği hâlde model ön kapıyı kapatırsa, hata videodadır. Prompt doğru olsa da videoyu yeniden üretmek gerekebilir.

</details>

<details>
<summary>Hatalı sahneyi nasıl düzeltirim?</summary>

İlk bozuk kareyi bul. Aynı kesmeyi, oyuncuyu ve ışığı koruyarak yalnızca hatalı hareketi değiştir. İki sürümü aynı zaman kodunda karşılaştır.

</details>

<details>
<summary>Yeni sohbette nasıl devam ederim?</summary>

Onaylı son videoyu ve handoff.md dosyasını birlikte ver. Gerçek son karenin yönünü ve nesne sahibini kontrol ettir.

</details>

## Katkı

Sorun bildirirken işletim sistemini, Python ve FFmpeg sürümünü, kişisel içerikten arındırılmış planı ve hatanın başladığı kareyi ekle. Değişikliklerde testleri çalıştır. Kadraj değiştiyse yeni kontrol görselini paylaş.

Techno-RYMA tarafından geliştirildi. MIT lisanslı bağımsız proje. Örnek kare bu proje için yapay zekâyla üretildi. Model ağırlıkları ve harici hizmetler pakete dahil değildir.
