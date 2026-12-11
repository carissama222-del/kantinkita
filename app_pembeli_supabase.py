import streamlit as st
import pandas as pd
from supabase import create_client
from uuid import uuid4

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Kantin Kita",
    page_icon="🍱",
    layout="wide"
)

# ==========================================
# KONEKSI SUPABASE
# ==========================================

@st.cache_resource
def koneksi_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

try:
    supabase = koneksi_supabase()
except Exception as e:
    st.error(
        "Koneksi ke Supabase gagal. Periksa file "
        ".streamlit/secrets.toml dan pastikan nama variabelnya benar."
    )
    st.code(str(e))
    st.stop()

# ==========================================
# DESAIN WEBSITE (CSS)
# ==========================================

st.markdown("""
<style>
    .stApp {
        background-color: #FFF9F0;
    }

    h1, h2, h3 {
        color: #333333;
    }

    .hero {
        background: linear-gradient(120deg, #F59E0B, #F97316);
        padding: 35px;
        border-radius: 18px;
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
        font-size: 38px;
    }

    .hero p {
        color: white;
        font-size: 17px;
    }

    .menu-card {
        background-color: white;
        padding: 18px;
        border-radius: 15px;
        border: 1px solid #F0E5D8;
        margin-bottom: 10px;
    }

    .price {
        color: #E87916;
        font-size: 21px;
        font-weight: bold;
    }

    .info-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #F0E5D8;
        text-align: center;
    }

    section[data-testid="stSidebar"] {
        background-color: #FFF0D9;
    }

    div.stButton > button {
        background-color: #F59E0B;
        color: white;
        border-radius: 10px;
        border: none;
        font-weight: bold;
    }

    div.stButton > button:hover {
        background-color: #EA580C;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATA MENU MAKANAN DAN MINUMAN
# ==========================================

menu = [
    {
        "id": 1,
        "nama": "Nasi Goreng",
        "kategori": "Makanan Berat",
        "harga": 10000,
        "emoji": "🍛",
        "deskripsi": "Nasi goreng dengan telur dan sayuran."
    },
    {
        "id": 2,
        "nama": "Ayam Geprek",
        "kategori": "Makanan Berat",
        "harga": 11000,
        "emoji": "🍗",
        "deskripsi": "Ayam crispy dengan sambal geprek."
    },
    {
        "id": 3,
        "nama": "Mie Goreng",
        "kategori": "Makanan Berat",
        "harga": 8000,
        "emoji": "🍜",
        "deskripsi": "Mie goreng dengan topping sayuran."
    },
    {
        "id": 4,
        "nama": "Nasi Ayam",
        "kategori": "Makanan Berat",
        "harga": 12000,
        "emoji": "🍱",
        "deskripsi": "Nasi putih dengan lauk ayam."
    },
    {
        "id": 5,
        "nama": "Roti Bakar",
        "kategori": "Makanan Ringan",
        "harga": 6000,
        "emoji": "🍞",
        "deskripsi": "Roti bakar dengan berbagai topping."
    },
    {
        "id": 6,
        "nama": "Kentang Goreng",
        "kategori": "Makanan Ringan",
        "harga": 5000,
        "emoji": "🍟",
        "deskripsi": "Kentang goreng renyah."
    },
    {
        "id": 7,
        "nama": "Es Teh",
        "kategori": "Minuman",
        "harga": 3000,
        "emoji": "🧋",
        "deskripsi": "Teh manis dingin menyegarkan."
    },
    {
        "id": 8,
        "nama": "Jus Jeruk",
        "kategori": "Minuman",
        "harga": 4000,
        "emoji": "🍊",
        "deskripsi": "Jus jeruk segar."
    },
    {
        "id": 9,
        "nama": "Air Mineral",
        "kategori": "Minuman",
        "harga": 3000,
        "emoji": "💧",
        "deskripsi": "Air mineral kemasan."
    },
    {
        "id": 10,
        "nama": "Es Cokelat",
        "kategori": "Minuman",
        "harga": 5000,
        "emoji": "🥤",
        "deskripsi": "Minuman cokelat dingin."
    }
]

# ==========================================
# SESSION STATE
# ==========================================

if "keranjang" not in st.session_state:
    st.session_state.keranjang = {}

if "pesanan_terakhir" not in st.session_state:
    st.session_state.pesanan_terakhir = None


def rupiah(angka):
    return "Rp" + f"{int(angka):,}".replace(",", ".")


def tambah_keranjang(menu_id):
    if menu_id in st.session_state.keranjang:
        st.session_state.keranjang[menu_id] += 1
    else:
        st.session_state.keranjang[menu_id] = 1


def kurangi_keranjang(menu_id):
    if menu_id in st.session_state.keranjang:
        st.session_state.keranjang[menu_id] -= 1

        if st.session_state.keranjang[menu_id] <= 0:
            del st.session_state.keranjang[menu_id]


# ==========================================
# SIDEBAR / NAVIGASI
# ==========================================

st.sidebar.title("🍱 KANTIN KITA")
st.sidebar.caption("Kantin Mahasiswa Hemat dan Praktis")
st.sidebar.divider()

halaman = st.sidebar.radio(
    "MENU NAVIGASI",
    [
        "🏠 Beranda",
        "🍽️ Daftar Menu",
        "🛒 Keranjang",
        "📋 Tentang Kami"
    ]
)

jumlah_keranjang = sum(st.session_state.keranjang.values())

st.sidebar.divider()
st.sidebar.metric("Jumlah Pesanan", jumlah_keranjang)
st.sidebar.caption("Makan hemat, kuliah semangat!")


# ==========================================
# HALAMAN BERANDA
# ==========================================

if halaman == "🏠 Beranda":

    st.markdown("""
    <div class="hero">
        <h1>🍱 Selamat Datang di Kantin Kita!</h1>
        <p>Solusi makan hemat dan praktis untuk mahasiswa.</p>
        <p>Nikmati makanan enak dengan harga ramah di kantong.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Kenapa Memilih Kantin Kita?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h1>💰</h1>
            <h3>Harga Hemat</h3>
            <p>Harga terjangkau untuk mahasiswa.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h1>⚡</h1>
            <h3>Praktis</h3>
            <p>Pemesanan mudah dan cepat.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <h1>🍜</h1>
            <h3>Menu Variatif</h3>
            <p>Banyak pilihan makanan dan minuman.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.subheader("⭐ Menu Favorit Mahasiswa")

    favorit = [menu[0], menu[1], menu[6]]
    kolom = st.columns(3)

    for i, item in enumerate(favorit):
        with kolom[i]:
            st.markdown(f"""
            <div class="menu-card">
                <h1 style="text-align:center">{item['emoji']}</h1>
                <h3>{item['nama']}</h3>
                <p>{item['deskripsi']}</p>
                <p class="price">{rupiah(item['harga'])}</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Tambah ke Keranjang",
                key=f"fav_{item['id']}",
                on_click=tambah_keranjang,
                args=(item["id"],),
                use_container_width=True
            )

    st.divider()
    st.info(
        "Silakan buka halaman Daftar Menu untuk melihat semua "
        "pilihan makanan dan minuman."
    )


# ==========================================
# HALAMAN DAFTAR MENU
# ==========================================

elif halaman == "🍽️ Daftar Menu":

    st.title("🍽️ Daftar Menu Kantin")
    st.write("Temukan makanan dan minuman favoritmu!")

    pencarian = st.text_input(
        "🔎 Cari menu makanan atau minuman",
        placeholder="Contoh: nasi goreng..."
    )

    kategori = st.selectbox(
        "Pilih Kategori",
        [
            "Semua",
            "Makanan Berat",
            "Makanan Ringan",
            "Minuman"
        ]
    )

    menu_filter = menu.copy()

    if kategori != "Semua":
        menu_filter = [
            item for item in menu_filter
            if item["kategori"] == kategori
        ]

    if pencarian:
        menu_filter = [
            item for item in menu_filter
            if pencarian.lower() in item["nama"].lower()
        ]

    st.caption(f"Menampilkan {len(menu_filter)} menu")

    if not menu_filter:
        st.warning("Menu tidak ditemukan. Coba kata kunci lain.")

    kolom = st.columns(3)

    for i, item in enumerate(menu_filter):

        with kolom[i % 3]:

            with st.container(border=True):

                st.markdown(
                    f"<h1 style='text-align:center'>{item['emoji']}</h1>",
                    unsafe_allow_html=True
                )

                st.subheader(item["nama"])
                st.caption(item["kategori"])
                st.write(item["deskripsi"])

                st.markdown(
                    f"<p class='price'>{rupiah(item['harga'])}</p>",
                    unsafe_allow_html=True
                )

                st.button(
                    "➕ Tambah Pesanan",
                    key=f"menu_{item['id']}",
                    on_click=tambah_keranjang,
                    args=(item["id"],),
                    use_container_width=True
                )


# ==========================================
# HALAMAN KERANJANG
# ==========================================

elif halaman == "🛒 Keranjang":

    st.title("🛒 Keranjang Belanja")
    st.write("Periksa kembali pesanan makananmu.")

    if not st.session_state.keranjang:

        st.info("Keranjang masih kosong. Yuk, pilih menu favoritmu!")
        st.image(
            "https://cdn-icons-png.flaticon.com/512/11329/11329060.png",
            width=130
        )

    else:

        total = 0

        for menu_id, jumlah in list(
            st.session_state.keranjang.items()
        ):

            item = next(
                m for m in menu if m["id"] == menu_id
            )

            subtotal = item["harga"] * jumlah
            total += subtotal

            with st.container(border=True):

                col1, col2, col3 = st.columns([3, 1, 1])

                with col1:
                    st.subheader(
                        f"{item['emoji']} {item['nama']}"
                    )
                    st.write(rupiah(item["harga"]))
                    st.caption(f"Subtotal: {rupiah(subtotal)}")

                with col2:
                    st.write("Jumlah")
                    st.write(f"**{jumlah}**")

                with col3:
                    st.write("Atur pesanan")

                    st.button(
                        "➕",
                        key=f"plus_{menu_id}",
                        on_click=tambah_keranjang,
                        args=(menu_id,)
                    )

                    st.button(
                        "➖",
                        key=f"minus_{menu_id}",
                        on_click=kurangi_keranjang,
                        args=(menu_id,)
                    )

                    st.button(
                        "🗑️",
                        key=f"hapus_{menu_id}",
                        on_click=lambda mid=menu_id:
                        st.session_state.keranjang.pop(mid, None)
                    )

        st.divider()
        st.subheader("Ringkasan Pembayaran")

        col1, col2 = st.columns(2)

        with col1:
            st.write("Total Harga")

        with col2:
            st.markdown(
                f"<h3 style='color:#E87916'>{rupiah(total)}</h3>",
                unsafe_allow_html=True
            )

        st.caption("Harga berdasarkan menu yang dipilih.")
        st.divider()
        st.subheader("📝 Checkout Pesanan")

        nama_pemesan = st.text_input(
            "Nama Pemesan",
            placeholder="Masukkan nama lengkap"
        )

        metode = st.selectbox(
            "Metode Pembayaran",
            [
                "Tunai (Bayar di Kantin)",
                "Transfer Bank",
                "QRIS"
            ]
        )

        if st.button(
            "✅ Konfirmasi Pesanan",
            use_container_width=True
        ):

            if not nama_pemesan.strip():
                st.warning(
                    "Silakan isi nama pemesan terlebih dahulu."
                )
            else:
                detail = []

                for menu_id, jumlah in st.session_state.keranjang.items():
                    item = next(
                        m for m in menu if m["id"] == menu_id
                    )

                    detail.append({
                        "nama": item["nama"],
                        "jumlah": int(jumlah),
                        "subtotal": int(item["harga"] * jumlah)
                    })

                order_data = {
                    "order_code": "KK-" + uuid4().hex[:10].upper(),
                    "buyer_id": str(uuid4()),
                    "buyer_name": nama_pemesan.strip(),
                    "fulfillment": "Takeaway",
                    "table_number": None,
                    "payment_method": metode,
                    "payment_status": "Belum Dibayar",
                    "order_status": "Menunggu",
                    "details": detail,
                    "total": int(total)
                }

            st.session_state.pesanan_terakhir = None

                try:
                   supabase.table("orders").insert(
    order_data,
    returning="minimal"
).execute()

                    st.session_state.pesanan_terakhir = {
                        "kode": order_data["order_code"],
                        "nama": nama_pemesan.strip(),
                        "metode": metode,
                        "detail": detail,
                        "total": int(total)
                    }

                    st.session_state.keranjang = {}
                    st.success(
                        "Pesanan berhasil dikirim ke Kantin Kita!"
                    )
                    st.rerun()

                except Exception as e:
                    st.error(
                        "Pesanan belum berhasil disimpan ke database."
                    )
                    st.code(str(e))


    # ======================================
    # BUKTI PESANAN TERAKHIR
    # ======================================

    if st.session_state.pesanan_terakhir:

        st.divider()
        st.success("Pesanan terakhir berhasil dikonfirmasi.")

        pesanan = st.session_state.pesanan_terakhir

        st.subheader("🧾 Bukti Pesanan")
        if pesanan.get("kode"):
            st.write(f"Kode Pesanan: {pesanan['kode']}")
        st.write(f"Nama: {pesanan['nama']}")
        st.write(f"Pembayaran: {pesanan['metode']}")

        for item in pesanan["detail"]:
            st.write(
                f"- {item['nama']} x {item['jumlah']} "
                f"= {rupiah(item['subtotal'])}"
            )

        st.subheader(f"Total: {rupiah(pesanan['total'])}")


# ==========================================
# HALAMAN TENTANG KAMI
# ==========================================

elif halaman == "📋 Tentang Kami":

    st.title("📋 Tentang Kantin Kita")

    st.markdown("""
    ## 🍱 Kantin Mahasiswa: Sistem Daftar Menu Hemat dan Praktis

    Kantin Kita merupakan sebuah website yang dirancang
    untuk memudahkan mahasiswa dalam melihat daftar menu
    makanan dan minuman di lingkungan kampus.

    Website ini bertujuan memberikan informasi mengenai
    pilihan makanan, kategori menu, dan harga sehingga
    mahasiswa dapat menentukan makanan sesuai kebutuhan
    dan anggaran mereka.

    ### Tujuan Website

    1. Mempermudah mahasiswa melihat daftar menu kantin.
    2. Menyediakan informasi harga makanan dan minuman.
    3. Membantu mahasiswa memilih menu sesuai anggaran.
    4. Mempermudah proses pemesanan makanan.
    5. Mengembangkan sistem informasi kantin berbasis web.

    ### Teknologi yang Digunakan

    - Python
    - Streamlit
    - Pandas
    - Supabase
    - Visual Studio Code
    """)

    st.info(
        "Kantin Kita - Makan Hemat, Kuliah Semangat!"
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    "<p style='text-align:center;color:gray;'>"
    "© 2026 Kantin Kita | Sistem Menu Kantin Mahasiswa"
    "</p>",
    unsafe_allow_html=True
)
