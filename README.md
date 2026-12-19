# Projeyi Dosyalarını Kurmak İçin Kodlar

1.Adım
pip install -r requirements.txt
2.Adım
python app.py

# Görev Yönetim API

## 1. Proje Hakkında

Görev Yönetim API, kullanıcıların görevlerini oluşturmasını, listelemesini, güncellemesini, silmesini ve aramasını sağlayan Python tabanlı bir REST API projesidir.

Proje Flask kullanılarak geliştirilmiş, verilerin saklanması için SQLite veritabanı kullanılmıştır.

## 2. Kullanılan Teknolojiler

- Python 3.14
- Flask
- SQLite
- Pytest
- Visual Studio Code

## 3. Proje Özellikleri

- Yeni görev ekleme
- Bütün görevleri listeleme
- ID numarasına göre görev görüntüleme
- Görev güncelleme
- Görev silme
- Görev başlığına göre arama
- Hatalı istekleri kontrol etme
- JSON formatında veri alışverişi
- Otomatik test sistemi

## 4. Veritabanı Yapısı

Veritabanında `gorevler` isimli tablo bulunmaktadır.

| Alan | Açıklama |
|---|---|
| id | Görevin benzersiz numarası |
| baslik | Görev başlığı |
| aciklama | Görev açıklaması |
| tamamlandi | Görevin tamamlanma durumu |
| olusturma | Görevin oluşturulma tarihi |

## 5. API Endpointleri

| HTTP Metodu | Endpoint | Açıklama |
|---|---|---|
| GET | / | API ana sayfası |
| GET | /api/gorevler | Görevleri listeleme |
| GET | /api/gorevler?q=python | Başlığa göre arama |
| GET | /api/gorevler/1 | ID ile görev getirme |
| POST | /api/gorevler | Yeni görev ekleme |
| PUT | /api/gorevler/1 | Görev güncelleme |
| DELETE | /api/gorevler/1 | Görev silme |

## 6. Kurulum

Proje klasöründe terminal açılır.

Sanal ortam oluşturulur:

```powershell
python -m venv python_projesi
```

Sanal ortam etkinleştirilir:

```powershell
.\python_projesi\Scripts\Activate.ps1
```

Gerekli paketler yüklenir:

```powershell
python -m pip install -r requirements.txt
```

## 7. Projeyi Çalıştırma

```powershell
python app.py
```

API şu adreste çalışır:

http://127.0.0.1:5000

## 8. API Kullanım Örnekleri

Aşağıdaki örnekler PowerShell üzerinden API'ye istek göndermek için hazırlanmıştır.

### Görev ekleme (POST)

```powershell
$body = @{
    baslik = "Arda akıllı"
    aciklama = "Python projesi"
} | ConvertTo-Json

$gorev = Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/gorevler" -Method POST -ContentType "application/json; charset=utf-8" -Body $body

$id = $gorev.id
```

### Görevleri listeleme (GET)

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/gorevler" -Method GET
```

### ID ile görev getirme (GET)

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/gorevler/$id" -Method GET
```

### Görev arama (GET)

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/gorevler?q=Python" -Method GET
```

### Görev güncelleme (PUT)

```powershell
$body = @{
    baslik = "Arda Python öğrenecek"
    aciklama = "Python API projesini tamamlayacak"
    tamamlandi = 1
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/gorevler/$id" -Method PUT -ContentType "application/json; charset=utf-8" -Body $body
```

### Görev silme (DELETE)

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/gorevler/$id" -Method DELETE
```

## 9. Otomatik Testler

Otomatik testleri çalıştırmak için:

```powershell
python -m pytest -v
```

Projede toplam 12 otomatik test bulunmaktadır.

Testlerde şu işlemler kontrol edilmektedir:

- Ana sayfanın çalışması
- Görev listeleme
- Görev ekleme
- ID ile görev getirme
- Başlığa göre arama
- Olmayan görevi getirme
- Görev güncelleme
- Olmayan görevi güncelleme
- Görev silme
- Olmayan görevi silme
- Hatalı JSON gönderme
- Başlık olmadan görev ekleme

## 10. Test Sonucu

Son test çalıştırmasında:

- Toplam test: 12
- Başarılı test: 12
- Başarısız test: 0

Bütün otomatik testler başarıyla tamamlanmıştır.

## 11. Geliştirici

Görev Yönetim API projesi Python, Flask ve SQLite kullanılarak geliştirilmiştir.
