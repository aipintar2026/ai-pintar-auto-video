import asyncio
import json
import os
import random
import time
import subprocess
import urllib.parse
import urllib.request
import urllib.error
from pathlib import Path
from datetime import date
from PIL import Image, ImageDraw, ImageFont
import edge_tts

# AI PINTAR — edukasi sederhana 30-45 detik dengan footage bergerak dari Pixabay
W, H, FPS = 1080, 1920, 30
VOICE = "id-ID-ArdiNeural"
# Tambahan narasi edukatif agar durasi tidak bergantung pada satu kalimat topik yang terlalu singkat.
NARRATION_EXTENSION = (
    "Saat mempraktikkannya, mulai dari contoh sederhana dan tentukan hasil yang ingin diperoleh. "
    "Jelaskan konteks secukupnya, lalu minta langkah yang bisa diperiksa satu per satu. "
    "Bandingkan hasil dengan kebutuhan sebenarnya dan sumber yang tepercaya. "
    "Jika ada bagian yang kurang tepat, perbaiki instruksi dan ulangi pemeriksaan. "
    "Jangan memasukkan kata sandi, nomor identitas, data pelanggan, atau informasi rahasia. "
    "Gunakan teknologi ini sebagai alat bantu, sementara keputusan akhir tetap berada pada manusia."
)

API_URL = "https://pixabay.com/api/videos/"

TOPICS = [
    {
        "title": "AI UNTUK MERANGKUM RAPAT",
        "queries": [
            "business meeting",
            "meeting notes",
            "office team discussion",
            "meeting minutes",
            "task management"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: ai untuk merangkum rapat."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Gunakan AI untuk merapikan catatan rapat menjadi keputusan dan daftar tugas. Jangan masukkan catatan rahasia, dan cocokkan rangkuman dengan catatan asli.",
        "caption": "AI UNTUK MERANGKUM RAPAT. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "BUAT CV LEBIH TERSTRUKTUR DENGAN AI",
        "queries": [
            "resume writing",
            "job application",
            "professional CV",
            "career planning",
            "person reviewing resume"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: buat cv lebih terstruktur dengan ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Berikan pengalaman dan keterampilan yang benar-benar kamu miliki. Minta AI menyusun CV sesuai lowongan, lalu periksa tanggal dan jangan mengarang pencapaian.",
        "caption": "BUAT CV LEBIH TERSTRUKTUR DENGAN AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "BELAJAR BAHASA DENGAN LATIHAN AI",
        "queries": [
            "language learning",
            "student studying",
            "language flashcards",
            "online conversation",
            "headphones student"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: belajar bahasa dengan latihan ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Minta AI menjadi teman latihan percakapan, memberi contoh kalimat, dan mengoreksi tata bahasa. Pelajari koreksinya dan berlatih secara rutin.",
        "caption": "BELAJAR BAHASA DENGAN LATIHAN AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "AI MEMBANTU RUMUS EXCEL",
        "queries": [
            "spreadsheet",
            "Excel formulas",
            "data table",
            "office analytics",
            "computer calculation"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: ai membantu rumus excel."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Jelaskan kolom dan hasil yang diinginkan, lalu minta rumus beserta penjelasannya. Uji pada data contoh dan jangan unggah data rahasia.",
        "caption": "AI MEMBANTU RUMUS EXCEL. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "MENULIS EMAIL KERJA PROFESIONAL",
        "queries": [
            "professional email",
            "office communication",
            "typing email",
            "business message",
            "email review"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: menulis email kerja profesional."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Jelaskan penerima, tujuan, dan nada email. AI bisa membuat draf ringkas, tetapi periksa nama, tanggal, lampiran, dan isi sebelum mengirim.",
        "caption": "MENULIS EMAIL KERJA PROFESIONAL. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "MENYUSUN KALENDER KONTEN DENGAN AI",
        "queries": [
            "content creator planning",
            "social media calendar",
            "video production",
            "marketing schedule",
            "creator laptop"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: menyusun kalender konten dengan ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Tentukan tema dan audiens, lalu minta ide dengan sudut berbeda. Pilih topik bermanfaat, jadwalkan produksi, dan evaluasi respons penonton.",
        "caption": "MENYUSUN KALENDER KONTEN DENGAN AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "PAHAMI HAK CIPTA SAAT MEMAKAI AI",
        "queries": [
            "digital art",
            "creative studio",
            "copyright documents",
            "graphic design",
            "licensed media"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: pahami hak cipta saat memakai ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Periksa ketentuan platform dan lisensi aset, terutama untuk penggunaan komersial. Simpan sumber musik, gambar, dan footage serta hindari menyalin karya tertentu.",
        "caption": "PAHAMI HAK CIPTA SAAT MEMAKAI AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "KENALI FOTO DAN VIDEO DEEPFAKE",
        "queries": [
            "deepfake technology",
            "video verification",
            "digital media",
            "fact checking",
            "cyber investigation"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: kenali foto dan video deepfake."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Periksa sumber awal, tanggal, dan konteks video. Bandingkan dengan sumber tepercaya dan jangan menyebarkan konten yang belum terverifikasi.",
        "caption": "KENALI FOTO DAN VIDEO DEEPFAKE. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "PROMPT AI DENGAN PERAN YANG JELAS",
        "queries": [
            "typing prompt",
            "AI chatbot",
            "digital assistant",
            "office planning",
            "computer writing"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: prompt ai dengan peran yang jelas."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Jelaskan peran, tujuan, konteks, dan format jawaban. Peran saja tidak menjamin hasil benar, jadi tetap periksa dan perbaiki instruksi.",
        "caption": "PROMPT AI DENGAN PERAN YANG JELAS. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "ATUR INSTRUKSI KHUSUS CHATBOT",
        "queries": [
            "chatbot settings",
            "digital assistant settings",
            "technology interface",
            "personalization",
            "user preferences"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: atur instruksi khusus chatbot."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Atur preferensi bahasa dan format yang berguna untuk banyak tugas. Hindari menyimpan informasi rahasia dan tinjau instruksi secara berkala.",
        "caption": "ATUR INSTRUKSI KHUSUS CHATBOT. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "RISET DENGAN AI DAN SUMBER TEPERCAYA",
        "queries": [
            "research laptop",
            "library study",
            "source checking",
            "online documents",
            "fact verification"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Mulai dari topik: riset dengan ai dan sumber tepercaya."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Gunakan AI untuk merumuskan pertanyaan dan kata kunci. Buka sumber asli, periksa tanggal, dan pastikan bukti mendukung kesimpulan.",
        "caption": "RISET DENGAN AI DAN SUMBER TEPERCAYA. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "LATIHAN WAWANCARA KERJA DENGAN AI",
        "queries": [
            "job interview",
            "career preparation",
            "interview meeting",
            "professional coaching",
            "candidate office"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: latihan wawancara kerja dengan ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Minta pertanyaan berdasarkan deskripsi pekerjaan, lalu jawab dengan pengalaman nyata. Gunakan umpan balik AI untuk memperjelas jawaban, bukan mengarang.",
        "caption": "LATIHAN WAWANCARA KERJA DENGAN AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "AI MEMBANTU MENGATUR WAKTU",
        "queries": [
            "time management",
            "daily planner",
            "task list",
            "calendar schedule",
            "productivity desk"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: ai membantu mengatur waktu."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Masukkan tugas, durasi, dan tenggat. Minta AI mengurutkan prioritas, membagi pekerjaan besar, serta sisakan waktu cadangan.",
        "caption": "AI MEMBANTU MENGATUR WAKTU. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "CHATBOT UNTUK LAYANAN PELANGGAN",
        "queries": [
            "customer service",
            "support chat",
            "business helpdesk",
            "customer support team",
            "small business"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: chatbot untuk layanan pelanggan."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Siapkan jawaban resmi untuk pertanyaan berulang dan tentukan kapan kasus diteruskan ke staf. Lindungi data pelanggan dan uji sebelum digunakan.",
        "caption": "CHATBOT UNTUK LAYANAN PELANGGAN. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "AI UNTUK DESKRIPSI PRODUK TOKO ONLINE",
        "queries": [
            "ecommerce product listing",
            "product packaging",
            "online seller",
            "product description",
            "inventory shop"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: ai untuk deskripsi produk toko online."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Berikan detail produk yang benar, lalu minta beberapa pilihan judul dan deskripsi. Periksa klaim agar tidak berlebihan atau menyesatkan.",
        "caption": "AI UNTUK DESKRIPSI PRODUK TOKO ONLINE. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "BUAT FOTO PRODUK DENGAN BANTUAN AI",
        "queries": [
            "product photography",
            "photo lightbox",
            "small business product",
            "product editing",
            "online store photo"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: buat foto produk dengan bantuan ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "AI dapat merapikan latar dan pencahayaan, tetapi jangan mengubah bentuk, warna, ukuran, atau fitur produk sehingga berbeda dari barang asli.",
        "caption": "BUAT FOTO PRODUK DENGAN BANTUAN AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "ANALISIS DATA SEDERHANA DENGAN AI",
        "queries": [
            "data analyst",
            "business charts",
            "spreadsheet",
            "data visualization",
            "statistics report"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: analisis data sederhana dengan ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Bersihkan data dan hapus identitas sebelum dibagikan. Jelaskan pertanyaan analisis, lalu verifikasi perhitungan dan kesimpulan AI.",
        "caption": "ANALISIS DATA SEDERHANA DENGAN AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "MENYUSUN PRESENTASI DARI IDE",
        "queries": [
            "business presentation",
            "presentation slides",
            "meeting room",
            "slide planning",
            "conference presentation"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: menyusun presentasi dari ide."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Jelaskan audiens, durasi, dan pesan utama. Minta alur presentasi, batasi satu gagasan per slide, lalu periksa angka dan sumber.",
        "caption": "MENYUSUN PRESENTASI DARI IDE. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "TERJEMAHAN AI PERLU DITINJAU",
        "queries": [
            "translation documents",
            "language study",
            "multilingual text",
            "international business",
            "translator laptop"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: terjemahan ai perlu ditinjau."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Tentukan pembaca dan gaya bahasa. Periksa nama, angka, serta istilah khusus; dokumen penting perlu ditinjau orang kompeten.",
        "caption": "TERJEMAHAN AI PERLU DITINJAU. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "AI MEMBANTU MEMAHAMI KODE",
        "queries": [
            "programmer coding",
            "software development",
            "debugging code",
            "developer workspace",
            "computer programming"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: ai membantu memahami kode."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Berikan potongan kode dan pesan error yang relevan, tanpa token rahasia. Minta penjelasan, uji di lingkungan aman, dan jalankan tes.",
        "caption": "AI MEMBANTU MEMAHAMI KODE. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "OTOMATISASI TUGAS BERULANG",
        "queries": [
            "workflow automation",
            "business process",
            "task automation",
            "digital workflow",
            "office computer"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: otomatisasi tugas berulang."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Petakan input, proses, dan hasil. Mulai dari tugas berisiko rendah, tambahkan validasi, dan pantau kegagalan.",
        "caption": "OTOMATISASI TUGAS BERULANG. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "BANGUN FAQ DARI PERTANYAAN PELANGGAN",
        "queries": [
            "FAQ website",
            "customer questions",
            "help center",
            "business support",
            "online service"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: bangun faq dari pertanyaan pelanggan."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Kelompokkan pertanyaan umum dan buat jawaban ringkas. Pastikan jawaban sesuai kebijakan terbaru dan perbarui saat layanan berubah.",
        "caption": "BANGUN FAQ DARI PERTANYAAN PELANGGAN. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "GUNAKAN AI SUARA DENGAN ETIS",
        "queries": [
            "voice recording",
            "microphone studio",
            "audio waveform",
            "voice narration",
            "audio production"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: gunakan ai suara dengan etis."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Gunakan suara secara sah dan jangan meniru suara seseorang tanpa izin. Periksa pengucapan dan jelaskan jika suara sintetis berpotensi disalahpahami.",
        "caption": "GUNAKAN AI SUARA DENGAN ETIS. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "CARI INFORMASI LEBIH CERDAS",
        "queries": [
            "internet search",
            "search engine",
            "online research",
            "web browsing",
            "digital information"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: cari informasi lebih cerdas."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Gunakan kata kunci spesifik, buka sumber asli, dan periksa tanggal. Simpan sumber tepercaya terutama untuk informasi yang cepat berubah.",
        "caption": "CARI INFORMASI LEBIH CERDAS. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "BUAT RENCANA BELAJAR PERSONAL",
        "queries": [
            "study schedule",
            "online learning",
            "student notebook",
            "learning desk",
            "education laptop"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: buat rencana belajar personal."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Tentukan target dan waktu yang tersedia. Minta AI menyusun sesi singkat, latihan, dan kuis, lalu sesuaikan berdasarkan hasil.",
        "caption": "BUAT RENCANA BELAJAR PERSONAL. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "PAHAMI ANALITIK MEDIA SOSIAL",
        "queries": [
            "social media analytics",
            "content creator statistics",
            "digital marketing metrics",
            "video views",
            "analytics dashboard"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: pahami analitik media sosial."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Pilih metrik sesuai tujuan dan bandingkan video sejenis. Perhatikan retensi, uji perbaikan satu per satu, dan gunakan data sebagai petunjuk.",
        "caption": "PAHAMI ANALITIK MEDIA SOSIAL. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "PENTINGNYA QC DALAM PRODUKSI AI",
        "queries": [
            "video editing",
            "editor timeline",
            "media production",
            "content review",
            "video studio"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: pentingnya qc dalam produksi ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Periksa gambar, audio, subtitle, dan alur cerita. Video yang rusak atau tidak sesuai narasi harus diperbaiki sebelum publikasi.",
        "caption": "PENTINGNYA QC DALAM PRODUKSI AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "LINDUNGI AKUN DENGAN AUTENTIKASI GANDA",
        "queries": [
            "two factor authentication",
            "account security",
            "cybersecurity",
            "mobile security",
            "password protection"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: lindungi akun dengan autentikasi ganda."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Aktifkan verifikasi dua faktor, simpan kode pemulihan dengan aman, jangan berikan OTP, dan periksa aktivitas login.",
        "caption": "LINDUNGI AKUN DENGAN AUTENTIKASI GANDA. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "PAHAMI JEJAK DIGITAL",
        "queries": [
            "social media privacy",
            "digital footprint",
            "online privacy",
            "internet profile",
            "privacy settings"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: pahami jejak digital."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Pikirkan sebelum mengunggah, periksa pengaturan privasi, dan hapus detail sensitif. Tinjau akun lama yang masih terbuka untuk publik.",
        "caption": "PAHAMI JEJAK DIGITAL. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    },
    {
        "title": "KETERAMPILAN MANUSIA DI ERA AI",
        "queries": [
            "team collaboration",
            "digital skills",
            "professional training",
            "problem solving",
            "workplace learning"
        ],
        "scenes": [
            [
                "KENALI MASALAH",
                "Topik hari ini: keterampilan manusia di era ai."
            ],
            [
                "TENTUKAN LANGKAH",
                "Susun cara menggunakan AI secara terarah."
            ],
            [
                "GUNAKAN DENGAN BIJAK",
                "Berikan konteks yang aman dan relevan."
            ],
            [
                "PERIKSA HASIL",
                "Validasi informasi sebelum digunakan."
            ],
            [
                "TERAPKAN DENGAN AMAN",
                "Gunakan hasil setelah ditinjau."
            ]
        ],
        "voice": "Komunikasi, pemecahan masalah, dan berpikir kritis tetap penting. Pelajari alat relevan, gunakan untuk berlatih, dan terus tingkatkan keahlian dasar.",
        "caption": "KETERAMPILAN MANUSIA DI ERA AI. Pelajari cara memanfaatkan AI secara praktis, aman, dan bijak. #AIPINTAR #BelajarAI #TipsAI"
    }
]

def run_cmd(args):
    subprocess.run(args, check=True)

def get_font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"
    ]
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def wrap(draw, text, font, max_width):
    words, lines, current = text.split(), [], ""
    for word in words:
        candidate = (current + " " + word).strip()
        if draw.textbbox((0, 0), candidate, font=font)[2] <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines

def make_overlay(number, heading, subtitle, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # Panel transparan agar footage tetap terlihat
    d.rounded_rectangle((55, 95, 1025, 250), 38, fill=(5, 20, 45, 205), outline=(60, 165, 255, 235), width=4)
    d.text((95, 145), "AI PINTAR • EDUKASI AI", font=get_font( thirty := 30, True), fill=(235, 247, 255, 255))
    d.rounded_rectangle((55, 1190, 1025, 1665), 45, fill=(4, 18, 42, 215), outline=(55, 145, 225, 240), width=4)
    d.text((100, 1235), f"0{number} / 05", font=get_font(34, True), fill=(90, 195, 255, 255))
    y = 1300
    for line in wrap(d, heading, get_font(54, True), 850)[:3]:
        d.text((100, y), line, font=get_font(54, True), fill=(255, 255, 255, 255))
        y += 68
    y += 20
    for line in wrap(d, subtitle, get_font(36), 850)[:3]:
        d.text((100, y), line, font=get_font(36), fill=(205, 230, 250, 255))
        y += 48
    d.rounded_rectangle((55, 1740, 1025, 1840), 28, fill=(12, 80, 145, 220))
    d.text((95, 1770), "Ikuti AI PINTAR untuk tips AI", font=get_font(34, True), fill=(255, 255, 255, 255))
    im.save(path)

def pixabay_video(api_key, query, destination, used_ids):
    """Unduh klip Pixabay yang belum dipakai; coba beberapa hasil dan retry jaringan."""
    params = urllib.parse.urlencode({
        "key": api_key,
        "q": query,
        "per_page": 50,
        "video_type": "film",
        "safesearch": "true"
    })
    url = API_URL + "?" + params
    last_error = None

    for attempt in range(1, 4):
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": "AI-PINTAR-Video/1.0"}
            )
            with urllib.request.urlopen(request, timeout=45) as response:
                data = json.loads(response.read().decode("utf-8"))

            hits = data.get("hits", [])
            candidates = [
                hit for hit in hits
                if str(hit.get("id", "")) not in used_ids
                and any(
                    hit.get("videos", {}).get(size, {}).get("url")
                    for size in ("medium", "large", "small")
                )
            ]
            random.shuffle(candidates)

            for hit in candidates:
                formats = hit.get("videos", {})
                selected = (
                    formats.get("medium")
                    or formats.get("large")
                    or formats.get("small")
                )
                if not selected or not selected.get("url"):
                    continue

                video_request = urllib.request.Request(
                    selected["url"], headers={"User-Agent": "Mozilla/5.0"}
                )
                try:
                    with urllib.request.urlopen(video_request, timeout=90) as response:
                        video_data = response.read()
                except Exception as download_error:
                    print(f"Footage ID {hit.get('id')} gagal diunduh; mencoba hasil lain.")
                    last_error = download_error
                    continue

                if len(video_data) > 100_000:
                    Path(destination).write_bytes(video_data)
                    clip_id = str(hit.get("id", ""))
                    if clip_id:
                        used_ids.add(clip_id)
                    print(f"FOOTAGE TERPILIH: ID {clip_id or 'tidak tersedia'}")
                    return clip_id

            if not candidates:
                raise RuntimeError(
                    f"Tidak ditemukan footage baru untuk '{query}' yang belum pernah dipakai. "
                    "Riwayat klip tetap dipertahankan agar tidak mengulang footage."
                )
            raise RuntimeError(
                f"Semua footage yang ditemukan gagal diunduh untuk pencarian: {query}"
            )

        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", errors="replace")
            print(f"PIXABAY HTTP ERROR: {error.code}")
            print(f"PIXABAY DETAIL: {detail[:1000]}")
            if error.code not in (429, 500, 502, 503, 504):
                raise RuntimeError(
                    f"Pixabay menolak permintaan (HTTP {error.code})."
                ) from error
            last_error = error
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            print(f"PIXABAY CONNECTION ERROR percobaan {attempt}/3: {error}")
            last_error = error

        if attempt < 3:
            time.sleep(attempt * 4)

    raise RuntimeError(f"Pixabay gagal setelah 3 percobaan: {last_error}")



def validate_topics():
    """Memeriksa kelengkapan struktur topik sebelum produksi."""
    if not TOPICS:
        raise RuntimeError("QC GAGAL: daftar TOPICS kosong.")

    for index, topic in enumerate(TOPICS, start=1):
        required = ("title", "queries", "scenes", "voice", "caption")
        missing = [key for key in required if not topic.get(key)]
        if missing:
            raise RuntimeError(
                f"QC GAGAL: topik ke-{index} tidak memiliki: {', '.join(missing)}"
            )

        if len(topic["scenes"]) != 5 or len(topic["queries"]) != 5:
            raise RuntimeError(
                f"QC GAGAL: topik '{topic['title']}' harus memiliki "
                "tepat 5 scenes dan 5 queries."
            )

        for scene_number, scene in enumerate(topic["scenes"], start=1):
            if not isinstance(scene, (tuple, list)) or len(scene) != 2:
                raise RuntimeError(
                    f"QC GAGAL: format adegan {scene_number} pada "
                    f"topik '{topic['title']}' tidak valid."
                )
            if not all(str(part).strip() for part in scene):
                raise RuntimeError(
                    f"QC GAGAL: judul/subjudul adegan {scene_number} "
                    f"pada topik '{topic['title']}' kosong."
                )

    print(f"QC STRUKTUR: {len(TOPICS)} topik lengkap, masing-masing 5 adegan.")


def quality_control_video(video_path):
    """Memeriksa file MP4 final: durasi, resolusi, dan audio."""
    video_path = Path(video_path)

    if not video_path.exists():
        raise RuntimeError("QC GAGAL: file MP4 tidak ditemukan.")
    if video_path.stat().st_size < 100_000:
        raise RuntimeError("QC GAGAL: ukuran MP4 terlalu kecil atau file kosong.")

    probe = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration:stream=codec_type,width,height",
            "-of", "json", str(video_path)
        ],
        capture_output=True, text=True, check=True
    )
    metadata = json.loads(probe.stdout)
    duration = float(metadata.get("format", {}).get("duration", 0))
    streams = metadata.get("streams", [])

    video_streams = [x for x in streams if x.get("codec_type") == "video"]
    audio_streams = [x for x in streams if x.get("codec_type") == "audio"]

    if not video_streams:
        raise RuntimeError("QC GAGAL: stream video tidak ditemukan.")
    if not audio_streams:
        raise RuntimeError("QC GAGAL: audio/narasi tidak ditemukan.")

    video_stream = video_streams[0]
    width = int(video_stream.get("width", 0))
    height = int(video_stream.get("height", 0))

    if (width, height) != (1080, 1920):
        raise RuntimeError(
            f"QC GAGAL: resolusi {width}x{height}; target 1080x1920."
        )
    if not 30 <= duration <= 46:
        raise RuntimeError(
            f"QC GAGAL: durasi akhir {duration:.1f} detik; target 30–45 detik "
            "dengan toleransi render."
        )

    print("QC VIDEO: LULUS")
    print(f"QC DURASI: {duration:.1f} detik")
    print(f"QC RESOLUSI: {width}x{height}")
    print("QC AUDIO: ditemukan")
    print(f"QC UKURAN FILE: {video_path.stat().st_size / (1024 * 1024):.1f} MB")


async def create_voice(text, output_file, rate="+0%"):
    """Buat narasi dengan retry jika layanan Edge TTS sementara tidak terjangkau."""
    last_error = None
    for attempt in range(1, 4):
        try:
            await edge_tts.Communicate(
                text=text, voice=VOICE, rate=rate, volume="+0%"
            ).save(str(output_file))
            if Path(output_file).exists() and Path(output_file).stat().st_size > 10_000:
                print(f"EDGE TTS: narasi berhasil dibuat pada percobaan {attempt}.")
                return
            raise RuntimeError("File audio tidak terbentuk atau terlalu kecil.")
        except Exception as error:
            last_error = error
            print(f"EDGE TTS gagal pada percobaan {attempt}/3: {error}")
            if attempt < 3:
                await asyncio.sleep(attempt * 5)
    raise RuntimeError(f"Edge TTS gagal setelah 3 percobaan: {last_error}")

def main():
    validate_topics()
    api_key = os.environ.get("PIXABAY_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Secret PIXABAY_API_KEY belum tersedia di GitHub Actions.")
    root = Path(__file__).resolve().parent
    output_dir, work_dir = root / "output", root / "work"
    output_dir.mkdir(exist_ok=True)
    work_dir.mkdir(exist_ok=True)

    # Riwayat footage disimpan di .cache dan dipulihkan oleh GitHub Actions cache.
    history_dir = root / ".cache"
    history_dir.mkdir(exist_ok=True)
    history_file = history_dir / "pixabay-history.json"
    if history_file.exists():
        try:
            used_ids = set(json.loads(history_file.read_text(encoding="utf-8")))
        except (json.JSONDecodeError, OSError):
            used_ids = set()
    else:
        used_ids = set()

    # Rotasi topik harian
    topic = TOPICS[date.today().timetuple().tm_yday % len(TOPICS)]
    audio = work_dir / "narration.mp3"
    narration_text = topic["voice"].strip()
    rate = "+0%"
    total = 0.0

    # Ukur durasi suara sebelum mengambil footage agar proses mahal tidak berjalan sia-sia.
    for attempt in range(1, 5):
        asyncio.run(create_voice(narration_text, audio, rate=rate))
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(audio)],
            capture_output=True, text=True, check=True
        )
        total = float(probe.stdout.strip())
        print(f"DURASI NARASI: {total:.1f} detik (percobaan validasi {attempt}/4)")

        if 30 <= total <= 45:
            print("DURASI SESUAI STANDAR AI PINTAR (30-45 detik).")
            break

        if total < 30 and attempt == 1:
            narration_text += " " + NARRATION_EXTENSION
            print("Narasi terlalu singkat; menambahkan penjelasan edukatif lalu membuat ulang suara.")
            continue
        if total < 30 and attempt == 2:
            narration_text += (
                " " + "Simpan hasil kerja, tinjau kembali setiap langkah, dan pastikan contoh yang digunakan "
                "tidak mengandung informasi pribadi. Periksa kembali sebelum membagikan hasil kepada orang lain."
            )
            print("Narasi masih singkat; menambahkan penutup praktik dan membuat ulang suara.")
            continue
        if total > 45 and rate == "+0%":
            rate = "+10%"
            print("Narasi terlalu panjang; menaikkan kecepatan suara sedikit dan mencoba ulang.")
            continue
        if total > 45 and rate == "+10%":
            rate = "+20%"
            print("Narasi masih terlalu panjang; menaikkan kecepatan suara dan mencoba ulang.")
            continue

        raise RuntimeError(
            f"QC NARASI GAGAL: durasi {total:.1f} detik, target 30-45 detik. "
            "Proses dihentikan sebelum footage diunduh."
        )
    else:
        raise RuntimeError(
            f"QC NARASI GAGAL: tidak berhasil mencapai 30-45 detik (terakhir {total:.1f} detik)."
        )

    duration = total / len(topic["scenes"])

    clips = []
    for i, ((heading, subtitle), query) in enumerate(zip(topic["scenes"], topic["queries"]), start=1):
        raw = work_dir / f"pixabay_{i}.mp4"
        overlay = work_dir / f"overlay_{i}.png"
        rendered = work_dir / f"scene_{i}.mp4"
        print(f"Mengambil footage {i}/5: {query}")
        pixabay_video(api_key, query, raw, used_ids)
        make_overlay(i, heading, subtitle, overlay)
        run_cmd([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(raw), "-loop", "1", "-i", str(overlay),
            "-t", f"{duration:.3f}",
            "-filter_complex",
            "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1[bg];[1:v]format=rgba[ov];[bg][ov]overlay=0:0,format=yuv420p[v]",
            "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "24",
            "-movflags", "+faststart", str(rendered)
        ])
        clips.append(rendered)

    concat = work_dir / "clips.txt"
    with concat.open("w", encoding="utf-8") as f:
        for clip in clips:
            f.write(f"file '{clip.resolve()}'\n")

    output = output_dir / "ai_pintar_video.mp4"
    run_cmd([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat), "-i", str(audio),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
        "-shortest", "-movflags", "+faststart", str(output)
    ])
    quality_control_video(output)
    history_file.write_text(
        json.dumps(sorted(used_ids), ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    print(f"RIWAYAT FOOTAGE: {len(used_ids)} ID tersimpan.")
    (output_dir / "caption.txt").write_text(topic["caption"], encoding="utf-8")
    print(f"BERHASIL: {output}")
    print(f"TOPIK: {topic['title']}")

if __name__ == "__main__":
    main()
