# TEST NOTLARI

## 1. Test Ortamı

Projenin test işlemleri Python `pytest` kütüphanesi kullanılarak gerçekleştirilmiştir.

- **Proje:** Görev Yönetim API
- **Test aracı:** pytest
- **Veritabanı:** SQLite
- **Test sayısı:** 12
- **Test veritabanı:** Testler sırasında ana veritabanından ayrı geçici bir veritabanı kullanılmıştır.

## 2. Test Senaryoları

| Test | Test Senaryosu | Beklenen Sonuç | Gerçekleşen Sonuç | Durum |
|---|---|---|---|---|
| T1 | Ana sayfaya GET isteği gönderilmesi | API bilgileri ve endpoint listesi dönmelidir. | API bilgileri başarıyla döndü. | Başarılı |
| T2 | Görevlerin listelenmesi | Görev listesi JSON formatında dönmelidir. | Görev listesi başarıyla döndü. | Başarılı |
| T3 | Yeni görev eklenmesi | Yeni görev oluşturulmalı ve 201 durum kodu dönmelidir. | Görev başarıyla oluşturuldu. | Başarılı |
| T4 | ID ile görev getirilmesi | İstenen görev bilgileri dönmelidir. | Görev bilgileri başarıyla getirildi. | Başarılı |
| T5 | Görev başlığına göre arama yapılması | Arama kelimesiyle eşleşen görevler listelenmelidir. | Arama işlemi doğru şekilde çalıştı. | Başarılı |
| T6 | Bulunmayan görevin getirilmesi | 404 durum kodu dönmelidir. | 404 durum kodu döndü. | Başarılı |
| T7 | Görev güncellenmesi | Görev bilgileri güncellenmeli ve 200 durum kodu dönmelidir. | Görev başarıyla güncellendi. | Başarılı |
| T8 | Bulunmayan görevin güncellenmesi | 404 durum kodu dönmelidir. | 404 durum kodu döndü. | Başarılı |
| T9 | Görev silinmesi | Görev silinmeli ve 204 durum kodu dönmelidir. | Görev başarıyla silindi. | Başarılı |
| T10 | Bulunmayan görevin silinmesi | 404 durum kodu dönmelidir. | 404 durum kodu döndü. | Başarılı |
| T11 | Hatalı JSON gönderilmesi | 400 durum kodu ve hata mesajı dönmelidir. | 400 durum kodu döndü. | Başarılı |
| T12 | Başlık bilgisi olmadan görev eklenmesi | 400 durum kodu ve doğrulama hatası dönmelidir. | 400 durum kodu döndü. | Başarılı |

## 3. Test Sonuçları

Testler aşağıdaki komut kullanılarak çalıştırılmıştır:

```bash
python -m pytest -v
```

Test çalıştırma sonucunda toplam 12 testin tamamı başarılı olmuştur.

```text
12 passed
```

## 4. Genel Değerlendirme

Gerçekleştirilen testler sonucunda API'nin temel CRUD işlemlerinin (Create, Read, Update, Delete) doğru çalıştığı görülmüştür.

Ayrıca hatalı veri gönderimi, bulunmayan kayıtların sorgulanması ve görev arama işlemleri de test edilmiştir.

Testler sırasında ana veritabanından ayrı bir test veritabanı kullanılarak mevcut proje verilerinin korunması sağlanmıştır.

**Sonuç:** Projenin test aşamasındaki 12 senaryosunun tamamı başarıyla tamamlanmıştır.