# Akıllı Görüntü İşleme Sistemi

## Proje Hakkında

Bu proje, farklı meyvelerin görüntüleri üzerinde temel ve ileri seviye görüntü işleme tekniklerini uygulamak amacıyla geliştirilmiştir.

Proje kapsamında elma, muz, portakal ve çilek görüntüleri incelenerek çürüme ve küf bölgelerinin tespit edilmesi hedeflenmiştir.

## Kullanılan Teknolojiler

- Python
- OpenCV
- NumPy
- Matplotlib
- Jupyter Notebook

## Proje İçeriği

### 1. Gün – Temel Görüntü İşleme
- Görüntü okuma ve görüntü özelliklerini inceleme
- RGB ve renk kanallarını ayırma
- Görüntü kırpma ve yeniden boyutlandırma
- Döndürme ve yansıtma
- Gri tonlama
- Gaussian Blur
- Canny kenar tespiti
- Parlaklık ve karanlık ayarı

### 2. Gün – Meyve Görüntüsü Analizi
- Elma, muz, portakal ve çilek görüntülerinin incelenmesi
- Gri tonlamaya dönüştürme
- Eşikleme yöntemiyle maske oluşturma
- Morfolojik işlemlerle maskeleri temizleme
- Şüpheli bölgelerin belirlenmesi
- Şüpheli bölge oranlarının hesaplanması
- Meyvelerin karşılaştırma grafiğinin oluşturulması

### 3. Gün – Son Düzenlemeler
- Sonuç görüntülerinin kaydedilmesi
- Karşılaştırma grafiğinin oluşturulması
- Proje dosyalarının düzenlenmesi
- Genel kontrol ve test işlemleri

## Klasör Yapısı

- `images/`: Kullanılan meyve görüntüleri
- `outputs/`: İşlem sonucunda oluşturulan görseller
- `01_Temel_Goruntu_Isleme.ipynb`: Temel görüntü işleme uygulamaları
- `02_Meyve_Goruntu_Analizi.ipynb`: Meyve görüntüsü analizleri

## Not

Muz görüntüsünde şüpheli bölge analizi ve oran hesaplaması yapılmıştır. Kırmızı renkle işaretleme aşaması tamamlanamamıştır.

## Geliştirici

Python ve OpenCV kullanılarak hazırlanmış görüntü işleme dersi projesidir.