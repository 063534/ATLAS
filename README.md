🌍 PROJECT ATLAS

Otonom Konteynır İzleme ve Enerji Optimizasyon Sistemi

"Sistem Kaynaklarını İzleyen, Karar Veren ve Koruyan Akıllı Gözcü"

📌 Proje Hakkında

ATLAS, Docker ekosistemi üzerinde çalışan servislerin kaynak tüketimlerini gerçek zamanlı olarak takip eden ve verimlilik analizi yaparak otonom kararlar alan bir Sistem Yönetim Aracıdır. Sadece bir izleme (monitoring) aracı değil, aynı zamanda belirlenen eşik değerlerine göre kaynak israfını önleyen aktif bir karar mekanizmasıdır.

🚀 Ana Özellikler

Özellik

Açıklama

🔍 Gerçek Zamanlı İzleme

Docker konteynırlarının RAM kullanımını saniyelik hassasiyetle takip eder.

🤖 Otonom Aksiyon (Pause)

Verimsizlik tespit edildiğinde servisi otomatik dondurarak kaynakları serbest bırakır.

📂 Akıllı Loglama

Tüm müdahaleleri tarih-saat damgasıyla atlas_log.txt dosyasına raporlar.

⚙️ Esnek Yapılandırma

Her konteynır için farklı RAM eşik değerleri (Threshold) tanımlanabilir.

🛠 Teknik Altyapı

Dil: Python 3.13

Kütüphaneler: docker-py, time, datetime

Ortam: Virtual Environment (venv) üzerinde izole edilmiş profesyonel yapı.

Mimarisi: Docker Engine API üzerinden Unix Socket bağlantısı.

📋 Kurulum ve Çalıştırma

1. Depoyu Klonlayın

git clone [https://github.com/063534/ATLAS.git](https://github.com/063534/ATLAS.git)
cd ATLAS


2. Sanal Ortamı Hazırlayın

python3 -m venv venv
source venv/bin/activate
pip install docker


3. Sistemi Başlatın

python3 check_ram.py


💡 Neden ATLAS?

Modern bulut bilişim sistemlerinde, kullanılmayan ama ayakta duran servisler ciddi bir maliyet ve enerji israfına yol açar. ATLAS, bu servisleri otonom olarak uyku moduna alarak:

✅ Donanım ömrünü uzatır.

✅ Elektrik ve enerji tüketimini azaltır.

✅ Sunucu maliyetlerini optimize eder.

Geliştirici: Betül Sıla Köroğlu Bilgisayar Programcılığı Öğrencisi | Ostim Teknik Üniversitesi
