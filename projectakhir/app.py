from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

datasets = {
    "kb": { "ibu", "ayah", "anak", "guru", "dokter", "presiden", "kucing", "burung", "ikan", "meja", "kursi", "buku", "mobil", "kebahagiaan", "kesedihan", "cinta", "kemarahan", "demokrasi", "keadilan", "kebebasan", "waktu", "udara", "pikiran", "gagasan", "kursi_malas", "televisi", "komputer", "smartphone", "internet", "bulan", "bintang", "matahari", "kertas", "pulpen", "tas", "sepatu", "pakaian", "makanan", "minuman", "nasi", "air", "kopi", "roti", "pintu", "jendela", "atap", "lantai", "cita_cita", "harapan", "impian", "kekuatan", "kelemahan", "pelajaran", "ujian", "nilai", "prestasi", "perusahaan", "bisnis", "uang", "ekonomi", "sejarah", "budaya", "tradisi", "agama", "keyakinan", "tuhan", "malaikat", "kendaraan", "pesawat", "kereta", "kapal", "atom", "molekul", "energi", "cahaya", "panas", "dingin", "warna", "suara", "kata", "kalimat", "cerita", "puisi", "lagu", "musik", "gambar", "foto", "lukisan", "patung", "film", "olahraga", "permainan", "catur", "bola", "pemain", "pemenang", "hadiah", "hukuman", "masalah", "solusi", "awal", "akhir", "penyebab", "akibat", "musim", "hujan", "salju", "angin", "badai", "gempa", "bencana", "kesehatan", "penyakit", "obat", "persahabatan", "keluarga", "komunitas", "masyarakat", "manusia", "kemanusiaan", "perjuangan", "kemenangan", "kegagalan", "kehidupan", "kematian", "kenangan", "masa_lalu", "masa_kini", "masa_depan"},
    
    "kg": { "aku", "chandboi", "saya", "kami", "kita", "kamu", "engkau", "anda", "kalian", "dia", "ia", "beliau", "mereka", "ini", "itu", "sini", "situ", "sana", "siapa", "apa", "mana", "berapa", "yang", "sesuatu", "seseorang", "masing masing", "para" },
    
    "kk": { "ibu","membaca", "menulis", "memasak", "membeli", "menjual", "memukul", "menyapu", "menonton", "mendengar", "melihat", "memakan", "meminum", "membawa", "mengambil", "memberikan", "mengirim", "menyetir", "menyalakan", "mematikan", "membuka", "menutup", "menyelesaikan", "mengerjakan", "memanggil", "menjawab", "memilih", "mencintai", "membenci", "menyukai", "mencari", "menemukan", "menunggu", "menyanyi", "menari", "berbicara", "bercerita", "mengajar", "belajar", "mengobati", "menyembuhkan", "merusak", "memperbaiki", "membersihkan", "mengotori", "memotong", "menempel", "mengukur", "menimbang", "menggambar", "melukis", "mengukir", "membangun", "merobohkan", "menciptakan", "menghancurkan", "melindungi", "menyerang", "tidur", "bangun", "duduk", "berdiri", "berjalan", "lari", "hidup", "mati", "pergi", "datang", "tiba", "pulang", "berangkat", "tinggal", "berada", "ada", "muncul", "hilang", "terjadi", "berubah", "berhenti", "melanjutkan", "bertambah", "berkurang", "lahir", "tumbuh", "berkembang", "layu", "mekar", "menguap", "mengering", "beku", "mencair", "mengalir", "berputar", "terpeleset", "terpental", "meledak", "meledakkan", "terbakar", "hancur", "retak", "patah", "melengkung", "lurus", "bengkok", "berbelok", "melambung", "meluncur", "melayang", "mendarat", "berenang", "menyelam", "terbang", "melompat", "merangkak", "merayap", "akan", "ingin", "mau", "harus", "perlu", "bisa", "dapat", "boleh", "mampu", "berhasil", "gagal", "mulai", "terus", "selesai", "berusaha", "mencoba", "berniat", "cenderung", "seharusnya", "semestinya", "dibaca", "ditulis", "dimasak", "dibeli", "dijual", "dipukul", "disapu", "ditonton", "didengar", "dilihat", "dimakan", "diminum", "dibawa", "diambil", "diberikan", "dikirim", "disetir", "dinyalakan", "dimatikan", "dibuka", "ditutup", "diselesaikan", "dikerjakan", "dipanggil", "dijawab", "dipilih", "dicintai", "dibenci", "disukai", "dicari", "ditemukan", "ditunggu", "dinyanyikan", "ditarikan", "dibicarakan", "diceritakan", "diajar", "dipelajari", "diobati", "disembuhkan", "dirusak", "diperbaiki", "dibersihkan", "dikotori", "dipotong", "ditempel", "diukur", "ditimbang", "digambar", "dilukis", "diukir", "dibangun", "dirobohkan", "diciptakan", "dihancurkan", "dilindungi", "diserang", "mandi", "berpakaian", "bersolek", "bercermin", "bersalaman", "berpelukan", "berciuman", "bertengkar", "berdebat", "berbagi", "bekerja_sama", "berjabat_tangan", "berpisah", "bertemu", "berkenalan", "bertegur_sapa", "berselisih", "bersatu", "berpadu", "berbaur", "berinteraksi", "baca", "tulis", "masak", "beli", "jual", "dengar", "lihat", "makan", "minum", "bawa", "ambil", "beri", "kirim", "nyalakan", "matikan", "buka", "tutup", "selesaikan", "kerjakan", "panggil", "jawab", "pilih", "cari", "temukan", "tunggu", "nyanyikan", "bicarakan", "ceritakan", "ajar", "pelajari", "obati", "sembuhkan", "bersihkan", "perbaiki", "potong", "ukur", "timbang", "gambar", "lukis", "ukir", "bangun", "lindungi" },
    
    "kd": { "di", "ke", "dari", "pada", "dalam", "atas", "bawah", "depan", "belakang", "samping", "antara", "sekitar", "untuk", "dengan", "tanpa", "oleh", "tentang", "hingga", "sampai", "sejak", "selama", "terhadap", "beserta", "bersama", "selain", "kecuali", "seperti", "bagai", "laksana", "via", "demi", "bagi" },
    
    "kw": { "sekarang", "nanti", "besok", "kemarin", "lusa", "tadi", "besok lusa", "kemarin dulu", "hari ini", "esok", "besok pagi", "besok siang", "besok malam", "kemarin pagi", "kemarin siang", "kemarin malam", "malam ini", "siang ini", "pagi ini", "tahun ini", "bulan ini", "minggu ini", "hari senin", "hari selasa", "hari rabu", "hari kamis", "hari jumat", "hari sabtu", "hari minggu", "bulan januari", "bulan februari", "bulan maret", "bulan april", "bulan mei", "bulan juni", "bulan juli", "bulan agustus", "bulan september", "bulan oktober", "bulan november", "bulan desember", "tahun depan", "tahun lalu", "abad ini", "milenium lalu", "sering", "jarang", "selalu", "biasanya", "pernah", "belum", "sudah", "sedang", "segera", "kemudian", "lalu", "sesudah", "sebelum", "setelah", "selesai", "sementara", "tatkala", "sewaktu", "ketika", "sambil", "seraya", "selagi", "selama", "sejak", "sampai", "hingga", "akhirnya", "akhir akhir ini", "belakangan", "dulu", "dahulu", "dulu kala", "tempo hari", "baru baru ini", "baru saja", "barusan", "tadi malam", "tadi pagi", "tadi siang", "sebentar lagi", "nanti malam", "nanti siang", "nanti sore", "sore ini", "petang ini", "pagi pagi", "siang siang", "malam malam", "tengah malam", "tengah hari", "dini hari", "subuh", "fajar", "senja", "maghrib", "isya", "kadang kadang", "sesekali", "acapkali", "kerapkali", "seringkali", "jarang jarang", "sekali sekali", "sekali", "dua kali", "berkali kali", "berulang kali", "tiada henti", "terus menerus", "tiada henti hentinya", "setiap hari", "tiap minggu", "tiap bulan", "tiap tahun", "rutin", "secara berkala", "adakalanya", "sewaktu waktu", "sebentar", "lama", "sejenak", "seketika", "sepanjang hari", "semalaman", "seharian", "seminggu", "setahun", "bertahun tahun", "berbulan bulan", "berhari hari", "sesaat", "sekilas", "selamanya", "untuk sementara", "dalam sekejap", "dalam hitungan detik", "dalam waktu dekat", "dalam waktu lama"},
    
    "kt": { "rumah", "gunung", "sekolah", "jakarta", "indonesia", "pasar", "hutan", "sungai", "laut", "langit", "surga", "neraka", "jalan", "jembatan", "kota", "desa", "provinsi", "negara", "benua", "dunia", "alam semesta", "lapangan", "gunung api", "rumah sakit", "kantor", "perpustakaan", "museum", "bandara", "stasiun", "terminal", "pelabuhan", "hotel", "restoran", "kafe", "warung", "toko", "supermarket", "mall", "apartemen", "kos", "asrama", "masjid", "gereja", "pura", "vihara", "istana", "penjara", "pabrik", "gudang", "laboratorium", "apotek", "bioskop", "bengkel", "kamar", "dapur", "toilet", "garasi", "halaman", "teras", "balkon", "aula", "pantai", "danau", "bukit", "lembah", "jurang", "gua", "pulau", "samudra", "selat", "teluk", "tanjung", "gurun", "sawah", "kebun", "taman", "rawa", "air terjun", "trotoar", "alun alun", "gang", "jalan raya", "halte", "pos satpam", "stadion" }
}

terminal_rules = {
    "S":   ["kb","kg"], 
    "P":   ["kk"],
    "O":   ["kb"],
    "Ket": ["kw"],
    "KD":  ["kd"],
    "KT":  ["kt"]
}

binary_rules = {
    "K":     ["S Sisa1"],
    "Sisa1": ["FK Ket"],
    "FK":    ["P O"],
    "Ket":   ["KD KT"]
}

# MENCARI TIPE KATA DARI DATASET
def jenis_kata(kata):
    tipe_kata = []
    kata_lower = kata.lower()
    for kategori, kata_set in datasets.items():
        if kata_lower in kata_set:
            tipe_kata.append(kategori)
    return tipe_kata

def unionCYK(cek, cekLen):
    if cekLen == 1:
        return cek[cekLen - 1]
    else:
        return list(set(cek[cekLen - 1]).union(unionCYK(cek, cekLen - 1)))

def hitungIsiTabel(tabel, i, j):
    
    k = 0
    hasil = []
    cek = []
    
    while(i+k+1 <= j):
        temp = []
        for a in range(len(tabel[i][i+k])):
            for b in range(len(tabel[i+k+1][j])):
                temp.append(tabel[i][i+k][a] + ' ' + tabel[i+k+1][j][b])
                
        cek.append(temp)
        k += 1
        
    cek = unionCYK(cek, len(cek))
   
    for aturan, pasangan_list in binary_rules.items():
        for c in cek:
            if c in pasangan_list:
                hasil.append(aturan)
                break
            
    hasil = list(dict.fromkeys(hasil))
    return hasil
    
def algoritma_cyk(str, start):
    tokens = str.split()
    n = len(tokens)
    
    if n == 0:
        return False, "Kalimat kosong!"
    
    tabel = [[[] for _ in range(n)] for _ in range(n)]
    i = 0
    
    for i in range(n):
        kata = tokens[i]
        
        tipe_token = jenis_kata(kata)
        if not tipe_token:
            return False, f"Kata {kata} tidak dikenal dalam kamus!"
        
        for kategori in tipe_token:
            for aturan, pasangan_list in terminal_rules.items():
                if kategori in pasangan_list:
                    tabel[i][i].append(aturan)
                    
    for i in range(n - 1):       
        for j in range(n - i - 1): 
            k = i + j + 1              
            
            isi = hitungIsiTabel(tabel, j, k)
            tabel[j][k] = isi
    
    if (start in tabel[0][n - 1]):
        return True, "Struktur Valid (SPOK Terpenuhi)"
    else:
        return False, "Struktur Tidak Valid (SPOK Tidak Terpenuhi)"
    
# --- ROUTES ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dictionary')
def dictionary():
    return render_template('dictionary.html', database=datasets)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    kalimat = data.get('sentence', '')
    
    if not kalimat:
        return jsonify({"valid": False, "message": "Kalimat kosong!"})

    is_valid, message = algoritma_cyk(kalimat, "K")
    
    results = []
    
    for kata in kalimat.split():
        types = jenis_kata(kata)
        results.append({
            'word': kata,
            'types': types if types else ["Tidak Dikenal"]
        })
        
    return jsonify({
        "valid": is_valid,
        "message": message
    })

if __name__ == '__main__':
    app.run(debug=True)