# 🍎 Akıllı Görüntü İşleme Sistemi

Klasik görüntü işleme teknikleri kullanılarak meyvelerdeki bozulma belirtilerinin tespit edilmesini amaçlayan Python tabanlı masaüstü uygulaması.

Proje kapsamında elma, muz, portakal ve çilek olmak üzere dört farklı meyve için bağımsız analiz uygulamaları geliştirilmiştir.

## 🎯 Projenin Amacı

Bu projenin amacı, dijital görüntüler üzerinden meyvelerin yüzeyindeki renk değişimlerini, kararmaları, küf oluşumlarını ve şüpheli bölgeleri tespit ederek yaklaşık bozulma oranını hesaplamaktır.

Sistem, kullanıcı tarafından seçilen meyve fotoğrafını analiz eder ve şüpheli olarak belirlenen bölgeleri görüntü üzerinde kırmızı renkle işaretler.

## 🛠️ Kullanılan Teknolojiler

- **Python:** Uygulamanın geliştirilmesi.
- **OpenCV:** Görüntü işleme ve analiz işlemleri.
- **NumPy:** Görüntü verilerinin ve piksel hesaplamalarının işlenmesi.
- **Pillow (PIL):** Görüntülerin masaüstü arayüzünde gösterilmesi.
- **Tkinter:** Masaüstü kullanıcı arayüzünün oluşturulması.
- **Jupyter Notebook:** Temel görüntü işleme çalışmalarının gerçekleştirilmesi.

> Projede makine öğrenmesi veya yapay zekâ modeli kullanılmamıştır. Analizler klasik görüntü işleme yöntemlerine dayanmaktadır.

## 🍇 Analiz Edilen Meyveler

| Meyve | Analiz edilen belirtiler |
|---|---|
| 🍎 Elma | Kahverengi lekeler ve kararmış bölgeler |
| 🍌 Muz | Kahverengi ve siyah yüzey lekeleri |
| 🍊 Portakal | Küf, renk değişimleri ve kararmalar |
| 🍓 Çilek | Kahverengi, koyu ve küflü bölgeler |

Her meyve için ayrı bir analiz algoritması ve masaüstü uygulaması geliştirilmiştir.

## ⚙️ Sistem Nasıl Çalışır?

1. Kullanıcı ana menüden analiz etmek istediği meyveyi seçer.
2. İlgili meyvenin analiz penceresi açılır.
3. Kullanıcı bilgisayarından bir fotoğraf seçer.
4. OpenCV ile görüntü işleme ve şüpheli bölge tespiti gerçekleştirilir.
5. Tespit edilen bölgeler orijinal görüntü üzerinde kırmızı renkle gösterilir.
6. Şüpheli piksel oranı hesaplanarak kullanıcıya sunulur.

**Şüpheli bölge oranı:**

Şüpheli piksel sayısının meyveye ait toplam piksel sayısına bölünmesiyle elde edilir.

## 📁 Proje Dosya Yapısı

```text
Smart-Image-Processing-System/
│
├── images/
│
├── outputs/
│
├── 01_Temel_Goruntu_Isleme.ipynb
├── 02_Meyve_Goruntu_Analizi.ipynb
│
├── app.py
├── elma_analiz.py
├── muz_analiz.py
├── portakal_analiz.py
├── cilek_analiz.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Kurulum

Projeyi bilgisayarınıza indirin veya klonlayın:

```bash
git clone https://github.com/mkaanozm/akilli-goruntu-isleme-sistemi.git
```

Proje klasörüne girin:

```bash
cd akilli-goruntu-isleme-sistemi
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

## ▶️ Uygulamayı Çalıştırma

Ana uygulamayı başlatmak için:

```bash
python app.py
```

Ana menü üzerinden dört farklı meyve analiz uygulamasına erişebilirsiniz.

## 📊 Önemli Notlar ve Sınırlılıklar

- Analiz sonuçları görüntüde tespit edilen şüpheli piksel oranını ifade eder.
- Hesaplanan oran, meyvenin laboratuvar ortamında ölçülmüş kesin çürüme oranı değildir.
- Işık, gölge, fotoğraf kalitesi ve meyve çeşidi analiz sonuçlarını etkileyebilir.
- Kullanılan renk eşikleri ve görüntü işleme parametreleri meyve türüne göre farklılık gösterir.
- Sistem, belirli görüntüler üzerinde test edilmiş klasik görüntü işleme tabanlı bir prototiptir.

## 👨‍💻 Geliştirme

Bu proje, görüntü işleme tekniklerini uygulamalı olarak öğrenmek ve Python ile masaüstü tabanlı bir görüntü analiz sistemi geliştirmek amacıyla hazırlanmıştır.

**Geliştirilen proje:** Akıllı Görüntü İşleme Sistemi

**Programlama dili:** Python

**Yöntem:** Klasik Görüntü İşleme