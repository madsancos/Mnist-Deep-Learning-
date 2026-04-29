import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image, ImageOps
import cv2

#  MODELİ YÜKLE
@st.cache_resource
def load_model():
    return tf.keras.models.load_model('mnist_model.keras')

model = load_model()

# SAYFA AYARLARI
st.set_page_config(page_title="MNIST Tahmin", layout="centered")

st.title("MNIST El Yazısı Tahmincisi")
st.write("El yazısı rakam fotoğrafı yükle (arka plan önemli değil).")

uploaded_file = st.file_uploader("Resim seç", type=["jpg", "png", "jpeg"])

# --- PREPROCESS FONKSİYONU ---
def preprocess_image(pil_img):
    # 1. grayscale
    img = np.array(pil_img.convert('L'))

    # 2. blur + threshold (noise azaltma)
    img = cv2.GaussianBlur(img, (5,5), 0)
    _, img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # 3. otomatik invert (arka plan kontrolü)
    if np.mean(img) > 127:
        img = cv2.bitwise_not(img)

    # 4. bounding box (rakamı crop et)
    coords = cv2.findNonZero(img)
    x, y, w, h = cv2.boundingRect(coords)
    img = img[y:y+h, x:x+w]

    # 5. padding (kenar boşluğu)
    pad = 20
    img = cv2.copyMakeBorder(img, pad, pad, pad, pad,
                             cv2.BORDER_CONSTANT, value=0)

    # 6. resize (28x28)
    img = cv2.resize(img, (28, 28), interpolation=cv2.INTER_AREA)

    # 7. normalize
    img = img.astype('float32') / 255.0
    img = img.reshape(1, 28, 28, 1)

    return img

# --- ANA AKIŞ ---
if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.image(image, caption="Yüklenen Resim", width=200)

    try:
        processed = preprocess_image(image)

        # Debug görüntü
        st.image(processed.reshape(28,28), caption="Modelin Gördüğü", width=150)

        # Tahmin
        prediction = model.predict(processed, verbose=0)
        digit = np.argmax(prediction)
        confidence = np.max(prediction)

        # Sonuç
        st.success(f"Tahmin: {digit}")
        st.write(f"Güven: %{confidence*100:.2f}")

        # Olasılık dağılımı
        st.bar_chart(prediction[0])

    except Exception as e:
        st.error(f"Hata oluştu: {e}")

# --- FOOTER (İMZA) ---
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center;">
        <p>Geliştirici: Serdar ÖNAL -  <b>Civil Engineer & Data Science Enthusiast</b></p>
        <p style="font-size: 0.8em; color: #888;">
            Bu model, %98.65 doğruluk oranı ile eğitilmiştir. 
            © 2026 - Yapay Zeka Mühendisliği Portfolyo Projesi
        </p>
    </div>
    """,
    unsafe_allow_html=True
)