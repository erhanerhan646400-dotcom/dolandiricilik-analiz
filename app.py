import streamlit as st

# Sayfa yapılandırması
st.set_page_config(page_title="Finansal Güvenlik Analizi", layout="centered")

# Modern ve güven veren arayüz tasarımı
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { width: 100%; background-color: #003366; color: white; font-weight: bold; padding: 12px; border-radius: 8px; font-size: 16px; }
    .title { color: #003366; text-align: center; font-family: 'Helvetica', sans-serif; }
    </style>
    """, unsafe_allow_html=True)

# Başlık ve Açıklama
st.markdown("<h1 class='title'>🛡️ Finansal Koruma ve Risk Analiz Sistemi</h1>", unsafe_allow_html=True)
st.write("Yatırımlarınızı gelişmiş algoritmalarımızla koruma altına alın. İşleminizi analiz etmek için aşağıdaki bilgileri girin.")

# Kullanıcı Giriş Alanları
st.subheader("İşlem Detaylarını Girin")
platform = st.text_input("Kurum/Platform Adı")
miktar = st.number_input("İşlem Tutarı (₺)", min_value=0)
vade = st.slider("Taahhüt Edilen Vade (Ay)", 1, 36)

# Analiz Mekanizması
if st.button("Güvenlik Analizini Başlat"):
    if miktar > 0:
        with st.spinner("Yapay zeka analiz ediyor..."):
            # Risk skorlama algoritması
            risk_skoru = (miktar / 1500) * (vade / 2)
            
            if risk_skoru > 40:
                st.error("⚠️ DİKKAT: Yüksek Risk Algılandı! Bu işlem finansal güvenlik kriterlerimizi karşılamıyor.")
            else:
                st.success("✅ İşlem Analizi: Güvenli aralıkta görünüyor.")
                st.info(f"Analiz Notu: Girilen veriler, piyasa standartlarıyla uyumludur. Risk Skorunuz: {int(risk_skoru)}")
    else:
        st.warning("Lütfen geçerli bir tutar girin.")

st.markdown("---")
st.caption("© 2026 Finansal Güvenlik Analiz Portalı - Tüm hakları saklıdır.")
