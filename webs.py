import streamlit as st 
import numpy as np 
import pandas as pd 
from infrace import * 

st.set_page_config(page_title="Prediksi Stock Market BRI", page_icon="🏢")

st.title("Prediksi Stock Market BRI📈")
st.write("Silahkan Masukan tanggal dan bulan")
c1, c2 = st.columns(2)
Tahun = c1.number_input("Tahun", min_value=2015, max_value=5000, value=2025, step=1)
Bulan = c2.number_input("Bulan", min_value=1, max_value=12, value=5, step=1)
tabel , rekom , w = Infrece_system([Tahun, Bulan])
st.pyplot(tabel.plot(x='Tanggal', y='Harga', kind='line' , 
                     title='Prediksi Harga Saham BRI' , grid=True , figsize=(20,10)).figure)
#abel.to_excel('Hasil.xlsx')
c1s, c2s = st.columns(2)
c2s.header("Rekomendasi Cerdas")
c2s.write(f"{rekom} , Waktu Eksekusi {np.round(w , decimals=2)} detik")
c1s.write(tabel)