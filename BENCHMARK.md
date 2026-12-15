# Scene direction · Sahne yönlendirmesi

**8 out of 10 successful scene directions — project team observation.** In 8 of 10 video trials, our team found that the shot plan, prompt and references worked together to achieve the intended scene. This small sample does not predict how many videos will be usable. This is not an independent benchmark, a model rating or an image-quality test. The repository’s automated tests check software, not creative performance.

## Score the direction separately

1. Before rendering, write down what must happen, in order: who acts, where they look or move, which object changes hands, who speaks and what the final frame shows.
2. Review the first take alongside the shot plan, prompt and references. Did the direction help achieve the intended action and timing? Count each scene once, before retries. A missing requirement, an ambiguous direction or a conflicting reference fails the direction assessment, even if the model guesses correctly.
3. Record the first completed video separately. If the instructions and guide agree but the model deviates, flag a model error. Keep the trial in the denominator. If the cause is uncertain, flag it for review rather than assuming the model is at fault.
4. Report successful directions / all reviewed scenes. For footage usability, separately report usable first videos / all completed first videos. Model errors can make footage unusable. Log service failures and retries separately.

A passenger gets into the back seat. “Close the door” leaves the door unspecified. If the prompt says “Keep the front door shut. The guard closes the rear door the passenger used” and the guide agrees, closing the front door is a video error.

## Türkçe

**10’da 8 başarılı yönlendirme — ekibin kendi gözlemi.** Ekibimizin 10 video denemesindeki gözlemine göre sahne planı, prompt ve referanslar 8 denemede istenen sonuca ulaşmada etkili oldu. Bu, her 10 videodan 8’inin hazır çıkacağı garantisi değil. Bu bağımsız bir kıyaslama değildir. Otomatik yazılım testleri yaratıcı başarıyı ölçmez.

1. Üretimden önce sahnenin şartlarını yaz: eylem sırası, oyuncular, yönler, nesneler, replikler ve son kare.
2. İlk çıktıyı plan, prompt ve referanslarla karşılaştır. Yönlendirme, hedeflenen eylem ve zamanlamayı elde etmede etkili oldu mu? Her sahneyi bir kez say. Model tesadüfen doğru yapsa bile eksik, belirsiz ya da çelişkili talimatı başarısız say.
3. İlk tamamlanan videoyu ayrıca değerlendir. Açık ve tutarlı talimat uygulanmadıysa model hatasını kaydet. Denemeyi toplamdan çıkarma. Nedeni belirsizse doğrudan modele yükleme; inceleme için işaretle.
4. **Sahne yönlendirmesi:** başarılı yönlendirme / incelenen sahne. **Video kullanılabilirliği:** kullanılabilir ilk video / tamamlanan ilk video. Model hataları ikinci sonucu etkileyebilir. Servis hatalarını ve tekrarları ayrı tut.

Yolcu arka koltuğa biniyor. Prompt yalnızca “kapıyı kapat” diyorsa hangi kapının kastedildiği belirsizdir. “Ön kapı kapalı kalır. Koruma, yolcunun bindiği arka kapıyı kapatır” yazdığı ve hareket rehberi de bunu gösterdiği hâlde model ön kapıyı kapatırsa, hata videodadır.

Beceri, sahnenin nasıl çekileceğini tarif eder; görüntü kalitesini artırmaz. Planlama hataları, eksik talimatlar ve çelişkili referanslar yönlendirme puanını düşürür. Modelin açık bir talimatı uygulamaması bu puana yansımaz; videoyu ayrıca değerlendiririz.
