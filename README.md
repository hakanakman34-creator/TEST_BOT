# Educationer PRO 🎓🤖

**Educationer PRO**, online eğitim platformlarındaki (başta [Elements of AI: Building AI](https://buildingai.elementsofai.com/) olmak üzere) tüm ders materyallerini otomatik olarak toplayıp zengin bir yerel Bilgi Tabanı (Knowledge Base) oluşturan ve yapay zeka destekli akıl yürütme motoruyla sınavları ve Python kodlama egzersizlerini otonom olarak çözen profesyonel bir eğitim otomasyon sistemidir.

---

## 🚀 Özellikler

1. **Otonom Tarayıcı & Oturum Yönetimi (Playwright)**:
   - Elements of AI platformuna otomatik giriş yapar.
   - Oturum çerezlerini (`auth_state.json`) saklar; sonraki çalıştırmalarda tekrar şifre sormadan devam eder.
   - İster canlı görsel modda (Headed), ister sessiz arka plan modunda (Headless) çalışır.

2. **Ders İçeriklerini Kazıma & Bilgi Tabanı (Knowledge Base)**:
   - Tüm bölümleri, formülleri (KaTeX/LaTeX formatını koruyarak) ve kod bloklarını ayrıştırır.
   - Hem **Markdown** (`.md`) hem de **HTML** (`.html`) formatında arşivler.
   - Tüm dersi tek bir kitapta birleştiren `Elements_of_AI_Building_AI_Full_Course_Book.md` rehberini otomatik üretir.
   - Hızlı semantik ve anahtar kelime aramaları için **SQLite FTS5** veri tabanı oluşturur.

3. **Yapay Zeka Destekli Sınav & Kodlama Çözücü Motoru**:
   - **Beginner**: Çoktan seçmeli ve mantık sorularını çözer.
   - **Intermediate & Advanced**: Python kodlama sorularını (NumPy, Scikit-learn, Simulated Annealing, Neural Networks vb.) yerel sandbox ortamında test edip hatasız çözer.
   - **Exercise 22 (Your AI Idea)**: Kursun bitirme projesi için akademik düzeyde özgün bir yapay zeka proje teklifi hazırlar.
   - **Gemini 3.7 Flash & 2.5 Flash** entegrasyonu ve dahili çevrimdışı doğrulama motoru.

---

## 🛠️ Kurulum

```bash
# 1. Bağımlılıkları yükleyin
pip install -r requirements.txt

# 2. Playwright Chromium tarayıcısını kurun
python -m playwright install chromium
```

---

## ⚙️ Yapılandırma

`config/config.yaml` dosyasından veya `.env` dosyasından ayarlarınızı düzenleyebilirsiniz:

`.env` dosyası:
```env
GEMINI_API_KEY=your_gemini_api_key_here
ELEMENTS_OF_AI_EMAIL=hakanakman34@gmail.com
ELEMENTS_OF_AI_PASSWORD=43Ataece34*
```

---

## 🎯 Kullanım

### 1. Tam Otomasyon (Hem Dersleri İndir Hem Sınavları Çöz)
```bash
python main.py --mode all
```

### 2. Yalnızca Ders Notlarını İndir ve Bilgi Tabanı Oluştur
```bash
python main.py --mode scrape
```

### 3. Yalnızca Sınavları ve Egzersizleri Tamamla
```bash
python main.py --mode solve --track intermediate
```

### 4. Arka Planda Sessizce Çalıştırma (Headless)
```bash
python main.py --mode all --headless
```

---

## 📂 Dosya Yapısı
- `data/knowledge_base/markdown/`: Bölüm bazında ders notları (Markdown formatında).
- `data/knowledge_base/html/`: Orijinal formatlı HTML arşivleri.
- `data/knowledge_base/Elements_of_AI_Building_AI_Full_Course_Book.md`: Birleştirilmiş tam ders kitabı.
- `data/knowledge_base/knowledge_base.sqlite`: Arama motoru destekli SQLite veritabanı.
- `data/state/auth_state.json`: Oturum durumu.
