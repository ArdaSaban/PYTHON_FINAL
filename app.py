from flask import Flask, jsonify, request
from db import init_db, get_db_connection

app = Flask(__name__)

app.config["TESTING"] = False


# Ana sayfa ve endpoint listesi
@app.route("/", methods=["GET"])
def ana_sayfa():
    return jsonify({
        "proje": "Görev Yönetim API",
        "mesaj": "API başarıyla çalışıyor!",
        "endpointler": [
            "GET /api/gorevler",
            "GET /api/gorevler/<id>",
            "POST /api/gorevler",
            "PUT /api/gorevler/<id>",
            "DELETE /api/gorevler/<id>"
        ]
    }), 200


# Bütün görevleri listeleme ve başlığa göre arama
@app.route("/api/gorevler", methods=["GET"])
def gorevleri_listele():
    conn = get_db_connection()

    arama = request.args.get("q")

    if arama:
        gorevler = conn.execute(
            "SELECT * FROM gorevler WHERE baslik LIKE ?",
            (f"%{arama}%",)
        ).fetchall()
    else:
        gorevler = conn.execute(
            "SELECT * FROM gorevler"
        ).fetchall()

    conn.close()

    return jsonify([dict(gorev) for gorev in gorevler]), 200


# ID ile tek görev getirme
@app.route("/api/gorevler/<int:gorev_id>", methods=["GET"])
def gorev_getir(gorev_id):
    conn = get_db_connection()

    gorev = conn.execute(
        "SELECT * FROM gorevler WHERE id = ?",
        (gorev_id,)
    ).fetchone()

    conn.close()

    if gorev is None:
        return jsonify({"hata": "Görev bulunamadı."}), 404

    return jsonify(dict(gorev)), 200


# Yeni görev ekleme
@app.route("/api/gorevler", methods=["POST"])
def gorev_ekle():
    veri = request.get_json(silent=True)

    if not isinstance(veri, dict):
        return jsonify({"hata": "Geçerli bir JSON nesnesi gönderilmelidir."}), 400

    baslik = veri.get("baslik")
    aciklama = veri.get("aciklama", "")

    if not isinstance(baslik, str) or not baslik.strip():
        return jsonify({"hata": "Görev başlığı zorunludur."}), 400

    if len(baslik) > 200:
        return jsonify({"hata": "Başlık en fazla 200 karakter olabilir."}), 400

    if not isinstance(aciklama, str):
        return jsonify({"hata": "Açıklama metin olmalıdır."}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        "INSERT INTO gorevler (baslik, aciklama) VALUES (?, ?)",
        (baslik.strip(), aciklama)
    )

    conn.commit()

    yeni_id = cursor.lastrowid

    yeni_gorev = conn.execute(
        "SELECT * FROM gorevler WHERE id = ?",
        (yeni_id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(yeni_gorev)), 201


# Görev güncelleme
@app.route("/api/gorevler/<int:gorev_id>", methods=["PUT"])
def gorev_guncelle(gorev_id):
    veri = request.get_json(silent=True)

    if not isinstance(veri, dict):
        return jsonify({"hata": "Geçerli bir JSON nesnesi gönderilmelidir."}), 400

    baslik = veri.get("baslik")
    aciklama = veri.get("aciklama", "")
    tamamlandi = veri.get("tamamlandi", 0)

    if not isinstance(baslik, str) or not baslik.strip():
        return jsonify({"hata": "Görev başlığı zorunludur."}), 400

    if len(baslik) > 200:
        return jsonify({"hata": "Başlık en fazla 200 karakter olabilir."}), 400

    if not isinstance(aciklama, str):
        return jsonify({"hata": "Açıklama metin olmalıdır."}), 400

    if type(tamamlandi) is not int or tamamlandi not in (0, 1):
        return jsonify({"hata": "Tamamlandı değeri 0 veya 1 olmalıdır."}), 400

    conn = get_db_connection()

    gorev = conn.execute(
        "SELECT id FROM gorevler WHERE id = ?",
        (gorev_id,)
    ).fetchone()

    if gorev is None:
        conn.close()
        return jsonify({"hata": "Görev bulunamadı."}), 404

    conn.execute(
        """
        UPDATE gorevler
        SET baslik = ?, aciklama = ?, tamamlandi = ?
        WHERE id = ?
        """,
        (baslik.strip(), aciklama, tamamlandi, gorev_id)
    )

    conn.commit()

    guncel_gorev = conn.execute(
        "SELECT * FROM gorevler WHERE id = ?",
        (gorev_id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(guncel_gorev)), 200


# Görev silme
@app.route("/api/gorevler/<int:gorev_id>", methods=["DELETE"])
def gorev_sil(gorev_id):
    conn = get_db_connection()

    gorev = conn.execute(
        "SELECT id FROM gorevler WHERE id = ?",
        (gorev_id,)
    ).fetchone()

    if gorev is None:
        conn.close()
        return jsonify({"hata": "Görev bulunamadı."}), 404

    conn.execute(
        "DELETE FROM gorevler WHERE id = ?",
        (gorev_id,)
    )

    conn.commit()
    conn.close()

    return "", 204


if __name__ == "__main__":
    with app.app_context():
        init_db()

    app.run(debug=True)
