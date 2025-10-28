# === KNOWLEDGE BASE ===
RULES = [
    {"if": "Diabetes", "then_dont": ["Gula", "Kue Manis", "Sirup", "Permen"], "then_recommend": ["Sayur Hijau", "Tahu", "Tempe", "Nasi Merah", "Buah Apel"]},
    {"if": "Darah Tinggi", "then_dont": ["Garam", "Lemak Jenuh", "Makanan Cepat Saji", "Kerupuk"], "then_recommend": ["Ikan", "Sayur Hijau", "Buah Pisang", "Nasi Merah"]},
    {"if": "Asam Urat", "then_dont": ["Jeroan", "Seafood", "Kacang Tanah"], "then_recommend": ["Sayur Hijau", "Nasi Merah", "Buah Pepaya"]},
    {"if": "Kolesterol Tinggi", "then_dont": ["Lemak Jenuh", "Daging Merah", "Gorengan"], "then_recommend": ["Ikan", "Sayur Hijau", "Buah Apel", "Tahu", "Tempe"]},
    {"if": "Gagal Ginjal", "then_dont": ["Jeroan", "Susu", "Keju", "Kacang Kedelai"], "then_recommend": ["Sayur Hijau", "Buah Pepaya", "Nasi Putih", "Ikan"]},
    {"if": "Obesitas", "then_dont": ["Gula", "Kue Manis", "Makanan Cepat Saji", "Gorengan"], "then_recommend": ["Sayur Hijau", "Brokoli", "Ikan", "Buah Apel"]},
    {"if": "Gastritis (Maag)", "then_dont": ["Kopi", "Soda", "Makanan Pedas", "Kafein"], "then_recommend": ["Nasi Putih", "Sayur Hijau", "Tempe", "Air Putih", "Buah Pisang"]}
]

ALL_FOOD = {
    "protein_hewani": ["Ikan", "Ayam", "Telur", "Udang", "Cumi", "Susu", "Keju", "Yogurt"],
    "protein_nabati": ["Tahu", "Tempe", "Kacang Merah", "Kacang Hijau", "Kacang Kedelai"],
    "karbohidrat": ["Nasi Putih", "Nasi Merah", "Roti Gandum", "Kentang", "Singkong", "Ubi"],
    "sayur_dan_buah": ["Sayur Hijau", "Brokoli", "Wortel", "Bayam", "Tomat", "Timun", "Buah Pisang", "Buah Apel", "Buah Pepaya", "Buah Jeruk"],
    "minuman": ["Air Putih", "Teh", "Kopi", "Soda", "Jus Buah"]
}

# === FUNGSI PEMROSESAN TEKS ===
def clean_and_format(text):
    """
    Membersihkan spasi, mengubah ke huruf kecil, 
    dan mengapitalisasi setiap kata (Title Case).
    Contoh: "  ikan, TELUR  " -> "Ikan, Telur"
    """
    if not text or not text.strip():
        return ""
    # strip() menghapus spasi awal/akhir, lower() ubah ke huruf kecil, title() kapitalisasi
    return text.strip().lower().title()

# === FORWARD CHAINING ENGINE ===
def forward_chaining(facts, alergi=None):
    """
    Menjalankan forward chaining untuk menentukan makanan 
    yang dilarang, direkomendasikan, dan diizinkan.
    """
    if alergi is None:
        alergi = []

    dont_set = set()
    recommend_set = set()

    # 1. Terapkan aturan berdasarkan penyakit
    for rule in RULES:
        if rule["if"] in facts:
            # set.update() lebih efisien daripada loop
            dont_set.update(rule["then_dont"])
            recommend_set.update(rule["then_recommend"])

    # 2. Tambahkan alergi yang sudah diformat ke daftar 'dont'
    dont_set.update(alergi)
    
    # Logika tambahan untuk mencocokkan item spesifik (alergi) dengan kategori (aturan)
    # Contoh: Jika alergi "Udang", larang juga "Seafood"
    if any(item in alergi for item in ["Udang", "Cumi", "Ikan"]):
        dont_set.add("Seafood")

    # 3. Filter rekomendasi: hapus semua yang ada di 'dont_set'
    # Ini adalah operasi "set difference"
    filtered_recommend = recommend_set - dont_set

    # 4. Buat daftar makanan yang diizinkan per kategori
    allowed_categorized = {}
    for category, foods in ALL_FOOD.items():
        # Gunakan list comprehension untuk memfilter
        allowed_foods_in_category = sorted([
            food for food in foods if food not in dont_set
        ])
        allowed_categorized[category] = allowed_foods_in_category

    # 5. Kembalikan hasil dalam bentuk dictionary
    return {
        "forbidden": sorted(list(dont_set)),
        "allowed": allowed_categorized,
        "recommended": sorted(list(filtered_recommend))
    }