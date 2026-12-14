# Video Generate Pro 🎬

### Yapay zekâ ile tek sahneden uzun metrajlı filme

**Hikâyeni anlat. Filmini sahne sahne yönet.**

**1.1 · Çekim öncesi hazırlık.** `index.html` ile taslağı kaydet, tekrar aç veya film planını yükle. Tarayıcı yönetmen dosyasını hazırlar, Python prova videosunu oluşturur. Nihai videoyu seçtiğin serviste üretirsin. [Devamlılık ve web](START.md#11--continuity-and-web)

**Yerel video kurulumu:** Windows: `setup.cmd` · macOS/Linux: `sh setup.sh` · [Kurulum rehberi](START.md#setup--kurulum). Sadece form için kurulum yok.

[**Projeyi indir**](https://github.com/Techno-RYMA/video-generate-pro/archive/refs/heads/main.zip) · [English](README.md) · [Başlangıç rehberi](START.md#türkçe) · [Demoyu izle](docs/demo.mp4) · [MIT](LICENSE)

![Son Sinyal — yağmurlu peronda bir görevli ve bir fener](demo/platform.jpg)

## Bugün ne çekiyoruz?

| Tek sahne | Kısa film | Uzun film |
| --- | --- | --- |
| Tek hareket ve güçlü bir bitiş | İlk plandan finale bağlanan sahneler | Baştan sona plan ve sıralı promptlar |
| **Dizi** | **Devam** | **Onarım** |
| Bölümler arasında tutarlılık | Onaylı klipten devam | Sorunlu anı tek tek düzelt |

Arşivi çıkar ve **index.html → Hemen dene** bölümünü aç. Hikâyeni, diyalog dilini, süreyi ve referans tercihini gir. Yönetmen dosyasını indirip [ChatGPT](adapters/chatgpt.txt), [Claude](adapters/video-generate-pro.zip), [Gemini](adapters/gemini.txt) veya [başka bir asistana](adapters/universal.md) ver.

1. **Full** ile tüm bekleyen sahnelerin promptlarını hazırla.
2. **Hybrid** ile filmi baştan sona planla, gerçek çıktıyı kontrol ederek ilerle.
3. **Step** ile tek sahneye odaklan, onayladığında devam et.

Asistan hikâyeni yapılandırır. Yerel araçlar zaman çizelgesini, çekim notlarını, promptları ve kadraj rehberini hazırlar. Son videoları seçtiğin hizmette üretip kurguda birleştirirsin. Seedance 2.5 önceliklidir. Diğer model seçimleri asistanı yönlendirir, doğrudan servise bağlanmaz.

[Üç sahneli örnek ve kullanım](START.md#türkçe) · [Örnek film planı](examples/film.json) · [Çekim yöntemi](DIRECTOR.md)

> Tren gelmeliydi. Oysa iki tıkırtı kilitli istasyonun içinden geldi.

Seedance 2.5 için sahne hazırlarken yönetmenin üç kararını görünür kıl. Seyirci nereye bakacak? Hangi anda kesilecek? Sonraki planda hangi ayrıntı korunacak?

Video Generate Pro bu kararları sessiz bir kadraj videosuna, kontrol görseline ve yükleme paketine dönüştürür. Python araçları yerelde çalışır. Son üretimi Dreamina gibi bir hizmette başlatırsın.

## Son Sinyal’i dene

Kaynak klasöründeki **index.html** dosyasını aç. Peron, fener ve bakış düğmeleriyle kesmelere atla. Promptu incele veya kendi ilk deneme oranını hesapla. İnternet ve API anahtarı gerekmez.

| Zaman | Kadraj | Yönetmen kararı |
| --- | --- | --- |
| 00–04 | Genel | Uzak ışık, tren beklentisini kurar. |
| 04–07 | Detay | Fener kadraja girer, ray sesi kesilir. |
| 07–12 | Yakın | Arkadan iki vuruş gelir. Dönmeden keseriz. |

![Her planın ilk, orta ve son karesi](docs/frames.jpg)

Demo tek bir görselin farklı kadrajlarını kullanır. Sesler ve oyuncu hareketleri üretim talimatında yer alır.

## Kurulum ve ilk deneme

Python 3.10 veya üzerini kur. [FFmpeg](https://ffmpeg.org/download.html) paketinde libx264 ve ffprobe bulunduğundan emin ol. Terminalde kaynak klasörünü aç. Windows'ta gerekirse python yerine py kullan.

```sh
python -m pip install -r requirements.txt
python vgp.py
```

1. **build/take-01/guide.qc.jpg** dosyasını aç. Her satır bir planın ilk, orta ve son karesidir.
2. **guide.cuts.json** kesme sınırlarını verir. Örnekte 24 fps, 96 ve 168. karelerde kesme, toplam 288 kare var.
3. **scene.zip** dosyasını çıkar. Önce guide.mp4, sonra platform.jpg yükle. [Promptu](demo/prompt.txt) yapıştır ve arayüzde iki medya bağlantısını kontrol et.
4. Süreyi ve hizmetin gösterdiği maliyeti kontrol et. Üretim sonrası [devam notunu](demo/handoff.md) gerçek görüntüye göre güncelle.

## Kendi sahnen

demo klasörünü private/scene01 olarak kopyala. Görseli, promptu, devam notunu ve [planı](demo/plan.json) güncelle. Tüm girdiler planla aynı dizinde olsun. Yalnız paylaşım hakkın olan dosyaları yayımla.

```sh
python vgp.py private/scene01/plan.json --out build/scene01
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
<summary>Video Generate Pro filmi kendisi mi üretiyor?</summary>

Kadraj rehberini, kontrol görselini ve yükleme ZIP’ini üretir. Nihai videoyu seçtiğin üretim hizmetinde sen başlatırsın.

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
<summary>Hedef gerçekten %90 mı?</summary>

Evet, bu bir tasarım hedefi. Performans iddiası için önceden seçilmiş sahneler, ilk çıktılar ve bağımsız değerlendirme gerekiyor. Henüz bir model başarı oranı yayımlamadık.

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
