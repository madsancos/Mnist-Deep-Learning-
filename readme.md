<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" />
  <img src="https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
</div>

# ✍️ MNIST El Yazısı Rakam Tanıma (Handwritten Digit Recognition)

Bu proje, **Bilgisayarlı Görü (Computer Vision)** disiplininin klasikleşmiş problemi olan el yazısı rakamların tanınması üzerine geliştirilmiştir. **CNN (Convolutional Neural Networks)** mimarisi kullanılarak geliştirilen model, **%98.65** doğruluk oranıyla yüksek performans sergilemektedir.

## 🏗️ Model Mimarisi ve Teknik Detaylar

Model, görüntü verilerindeki mekansal özellikleri (spatial features) yakalamak için optimize edilmiş bir Evrişimli Sinir Ağı (CNN) üzerine inşa edilmiştir:

- **Mimari:** Çok katmanlı Evrişimli (Conv2D) katmanlar, Havuzlama (MaxPooling) ve son aşamada Sınıflandırma (Dense) katmanları.
- **Doğruluk (Accuracy):** Test verisi üzerinde **%98.65** başarı.
- **Görüntü İşleme:** Kullanıcı tarafından yüklenen görseller, modelin giriş boyutu olan 28x28 piksel formatına otomatik olarak normalize edilmekte ve gri ölçeğe (grayscale) dönüştürülmektedir.



## 🚀 Öne Çıkan Özellikler

- **Yüksek Başarı Oranı:** Optimize edilmiş hiper-parametreler ile minimum hata payı.
- **Canlı Tahmin Arayüzü:** Streamlit entegrasyonu sayesinde kullanıcıların kendi el yazılarını yükleyip gerçek zamanlı sonuç alabileceği interaktif yapı.
- **Olasılık Dağılımı:** Tahmin sonuçlarının `Softmax` çıktılarını barındıran interaktif görselleştirmeler.

## 🛠️ Teknik Yığın (Tech Stack)

| Kategori | Teknoloji / Kütüphane |
| :--- | :--- |
| **Derin Öğrenme** | TensorFlow / Keras |
| **Web Arayüzü** | Streamlit |
| **Görüntü İşleme** | OpenCV, PIL (Pillow), NumPy |
| **Görselleştirme** | Matplotlib |

## 💻 Kurulum ve Kullanım

1. Depoyu yerelinize klonlayın:
   ```bash
   git clone [https://github.com/madsancos/MNIST-Handwritten-Digit-Recognition.git](https://github.com/madsancos/MNIST-Handwritten-Digit-Recognition.git)
   ```

## 📝 Mühendislik Notu
Modelin eğitim süreci, kayıp (loss) fonksiyonunun minimizasyonu ve katman yapısı analizi MNIST_Digit_Recognition.ipynb dosyasında detaylandırılmıştır. Uygulama, el yazısını bir "tensör" olarak işleyerek sınıflandırma yapmaktadır.

---
## 👤 Geliştirici
**Serdar ÖNAL**
*İnşaat Mühendisi & Yapay Zeka Geliştiricisi*  2026