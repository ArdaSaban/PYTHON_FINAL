
import pytest
from app import app
from db import init_db


# Her test için ayrı veritabanı oluştur
@pytest.fixture
def client(tmp_path):
    app.config["TESTING"] = True
    app.config["DATABASE"] = str(tmp_path / "test_gorevler.db")

    with app.app_context():
        init_db()

    with app.test_client() as test_client:
        yield test_client


# T1: Ana sayfanın çalışması
def test_ana_sayfa(client):
    cevap = client.get("/")

    assert cevap.status_code == 200
    assert "Görev Yönetim API" in cevap.get_json()["proje"]


# T2: Boş görev listesini getirme
def test_gorevleri_listele(client):
    cevap = client.get("/api/gorevler")

    assert cevap.status_code == 200
    assert cevap.get_json() == []


# T3: Yeni görev ekleme
def test_gorev_ekle(client):
    cevap = client.post("/api/gorevler", json={
        "baslik": "Python öğren",
        "aciklama": "API projesi yap"
    })

    assert cevap.status_code == 201
    assert cevap.get_json()["baslik"] == "Python öğren"


# T4: ID ile görev getirme
def test_gorev_getir(client):
    ekleme = client.post("/api/gorevler", json={
        "baslik": "Ders çalış",
        "aciklama": "Python tekrar et"
    })

    gorev_id = ekleme.get_json()["id"]
    cevap = client.get(f"/api/gorevler/{gorev_id}")

    assert cevap.status_code == 200
    assert cevap.get_json()["baslik"] == "Ders çalış"


# T5: Başlığa göre arama
def test_gorev_arama(client):
    client.post("/api/gorevler", json={
        "baslik": "Python öğren",
        "aciklama": "Programlama"
    })

    cevap = client.get("/api/gorevler?q=Python")

    assert cevap.status_code == 200
    assert len(cevap.get_json()) == 1
    assert cevap.get_json()[0]["baslik"] == "Python öğren"


# T6: Olmayan görevi getirme
def test_gorev_bulunamadi(client):
    cevap = client.get("/api/gorevler/999")

    assert cevap.status_code == 404


# T7: Görev güncelleme
def test_gorev_guncelle(client):
    ekleme = client.post("/api/gorevler", json={
        "baslik": "Eski başlık",
        "aciklama": "Eski açıklama"
    })

    gorev_id = ekleme.get_json()["id"]

    cevap = client.put(f"/api/gorevler/{gorev_id}", json={
        "baslik": "Yeni başlık",
        "aciklama": "Yeni açıklama",
        "tamamlandi": 1
    })

    assert cevap.status_code == 200
    assert cevap.get_json()["baslik"] == "Yeni başlık"
    assert cevap.get_json()["tamamlandi"] == 1


# T8: Olmayan görevi güncelleme
def test_olmayan_gorevi_guncelle(client):
    cevap = client.put("/api/gorevler/999", json={
        "baslik": "Yeni başlık",
        "aciklama": "Yeni açıklama",
        "tamamlandi": 0
    })

    assert cevap.status_code == 404


# T9: Görev silme
def test_gorev_sil(client):
    ekleme = client.post("/api/gorevler", json={
        "baslik": "Silinecek görev",
        "aciklama": "Silme testi"
    })

    gorev_id = ekleme.get_json()["id"]
    cevap = client.delete(f"/api/gorevler/{gorev_id}")

    assert cevap.status_code == 204


# T10: Olmayan görevi silme
def test_olmayan_gorevi_sil(client):
    cevap = client.delete("/api/gorevler/999")

    assert cevap.status_code == 404


# T11: Hatalı JSON gönderme
def test_hatali_json(client):
    cevap = client.post(
        "/api/gorevler",
        data="bu bir json değil",
        content_type="application/json"
    )

    assert cevap.status_code == 400


# T12: Başlık olmadan görev ekleme
def test_baslik_olmadan_gorev_ekle(client):
    cevap = client.post("/api/gorevler", json={
        "aciklama": "Başlık gönderilmedi"
    })

    assert cevap.status_code == 400
