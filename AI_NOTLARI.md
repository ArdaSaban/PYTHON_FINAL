# YAPAY ZEKÂ KULLANIM NOTLARI

## 1. Giriş

Bu doküman, Görev Yönetim API projesinin geliştirilmesi sırasında yapay zekâ destekli araçlardan yararlanılan aşamaları açıklamak amacıyla hazırlanmıştır.

Yapay zekâ; yazılım mimarisinin oluşturulması, Flask framework'ünün kullanılması, veritabanı işlemleri, API endpointlerinin geliştirilmesi, hata kontrolü ve otomatik testlerin hazırlanması konularında yardımcı kaynak olarak kullanılmıştır.

## 2. Kullanılan Yapay Zekâ Aracı

- **Araç:** Yapay Zekâ Destekli Asistan
- **Kullanım dönemi:** Aralık 2026
- **Kullanım amacı:** Yazılım geliştirme, teknik açıklama, hata analizi ve dokümantasyon desteği.

## 3. Yapay Zekâ ile Gerçekleştirilen Soru-Cevaplar

### Soru 1: Flask kullanılarak REST API nasıl oluşturulur?

**Amaç:** Projenin temel yapısını oluşturmak ve Flask framework'ünün kullanımını öğrenmek.

**Yapay zekâ cevabının özeti:**

Flask kullanılarak bir uygulama oluşturulabilir. `@app.route()` dekoratörü aracılığıyla URL adresleri ve HTTP metotları tanımlanabilir. Bu adreslere gelen istekler ilgili Python fonksiyonları tarafından karşılanır.

**Değerlendirme:**

Verilen açıklama doğrultusunda Flask uygulaması oluşturulmuş ve görev yönetimi için gerekli API endpointleri geliştirilmiştir.

### Soru 2: SQLite veritabanı Flask uygulamasına nasıl bağlanır?

**Amaç:** Görev bilgilerinin kalıcı olarak saklanmasını sağlamak.

**Yapay zekâ cevabının özeti:**

Python'un yerleşik `sqlite3` modülü kullanılarak SQLite veritabanına bağlantı kurulabilir. SQL sorguları aracılığıyla veri ekleme, listeleme, güncelleme ve silme işlemleri gerçekleştirilebilir.

**Değerlendirme:**

Önerilen yöntem uygulanarak `db.py` dosyası oluşturulmuş ve görev bilgilerinin `gorevler` tablosunda saklanması sağlanmıştır.

### Soru 3: REST API içerisinde CRUD işlemleri nasıl gerçekleştirilir?

**Amaç:** Görevler üzerinde temel veri yönetimi işlemlerini gerçekleştirmek.

**Yapay zekâ cevabının özeti:**

CRUD işlemleri HTTP metotları kullanılarak gerçekleştirilir:

- GET: Verileri görüntüleme.
- POST: Yeni veri ekleme.
- PUT: Mevcut veriyi güncelleme.
- DELETE: Veriyi silme.

**Değerlendirme:**

Bu yöntemler projeye uygulanmış ve görevler üzerinde dört temel işlem başarıyla gerçekleştirilmiştir.

### Soru 4: API isteklerinde veri doğrulama ve hata kontrolü nasıl yapılır?

**Amaç:** Kullanıcı tarafından gönderilen hatalı verilerin kontrol edilmesi.

**Yapay zekâ cevabının özeti:**

Flask içerisinde `request.get_json()` kullanılarak JSON verileri alınabilir. Gelen verilerin türü ve zorunlu alanları kontrol edilebilir. Hatalı isteklerde 400, bulunamayan kaynaklarda 404 HTTP durum kodu döndürülebilir.

**Değerlendirme:**

Görev başlığının boş bırakılması, geçersiz JSON gönderilmesi ve bulunmayan görevlerin istenmesi gibi durumlar için hata kontrolleri uygulanmıştır.

### Soru 5: API içerisinde arama özelliği nasıl geliştirilir?

**Amaç:** Kullanıcıların görevleri başlık bilgilerine göre arayabilmesini sağlamak.

**Yapay zekâ cevabının özeti:**

URL üzerinden `q` isimli sorgu parametresi alınabilir. SQLite içerisindeki `LIKE` operatörü kullanılarak başlık alanında arama yapılabilir.

**Değerlendirme:**

`GET /api/gorevler?q=python` endpointi geliştirilmiş ve görev başlığına göre arama işlemi başarıyla test edilmiştir.

### Soru 6: Pytest kullanılarak API testleri nasıl hazırlanır?

**Amaç:** Geliştirilen API işlemlerinin otomatik olarak kontrol edilmesi.

**Yapay zekâ cevabının özeti:**

Pytest kütüphanesi kullanılarak fonksiyonların beklenen sonuçları üretip üretmediği kontrol edilebilir. Flask'ın `test_client()` özelliği sayesinde uygulamaya gerçek sunucu başlatmadan HTTP istekleri gönderilebilir.

**Değerlendirme:**

Proje için 12 otomatik test hazırlanmıştır. Testler çalıştırıldığında 12 testin tamamı başarılı olmuştur.

## 4. Kodların Çalışma Mantığına İlişkin Açıklamalar

### 4.1. Route Yapısı

Flask içerisinde route yapısı, gelen HTTP isteklerinin ilgili fonksiyonlara yönlendirilmesini sağlar.

Örnek:

`@app.route("/api/gorevler", methods=["GET"])`

Bu tanımlama, belirtilen adrese GET isteği gönderildiğinde görev listeleme fonksiyonunun çalışmasını sağlar.

### 4.2. SQL Sorguları ve Veri Doğrulama

SQLite veritabanı üzerinde gerçekleştirilen işlemlerde SQL sorguları kullanılır.

Örnek:

`INSERT INTO gorevler (baslik, aciklama) VALUES (?, ?)`

Bu sorgu yeni bir görevin veritabanına eklenmesini sağlar. Soru işaretleri, parametrelerin güvenli şekilde sorguya aktarılmasına yardımcı olur.

Veri doğrulama işlemleri ise gönderilen bilgilerin uygunluğunu kontrol eder. Örneğin görev başlığının boş olmaması ve metin türünde gönderilmesi gerekir.

## 5. Genel Değerlendirme

Proje geliştirme sürecinde yapay zekâ destekli araçlardan teknik bilgi edinme, kodların çalışma mantığını anlama, hata çözme ve test senaryoları oluşturma amacıyla yararlanılmıştır.

Yapay zekâ tarafından sunulan öneriler proje gereksinimleri doğrultusunda değerlendirilmiş, uygun bulunan çözümler uygulamaya aktarılmış ve test edilmiştir.

Bu süreçte yapay zekâ, yazılım geliştirme çalışmalarını destekleyen yardımcı bir araç olarak kullanılmıştır.