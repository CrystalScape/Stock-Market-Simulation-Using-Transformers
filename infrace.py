import torch
from ModelReg import * 
import numpy as np 
import pandas as pd 
import time 
from ModelReg import * 
import pickle as pkl

def Knowgle_Base(tahun_bulan:torch.Tensor): 
    Models.load_state_dict(torch.load('Enc1_BRI.pt'))
    prediksi = Models(tahun_bulan)
    y_trnsfm = pkl.load(open('minmax2.pkl','rb'))
    prediksi = y_trnsfm.inverse_transform(prediksi.detach().numpy())
    kondisi = []
    prediksi = np.transpose(prediksi , (1,0))
    for i in range(len(prediksi[0])): 
        if prediksi[0][i] > prediksi[0][i-1] : 
            kondisi.append('Naik')
        else : 
            kondisi.append('Turun')
    return prediksi , kondisi

def Infrece_system(tahun_bulan:list):
    start = time.time() 
    bulan = 30 if tahun_bulan[1] != 2 else 28
    data = [tahun_bulan for _ in range(bulan)]
    data = np.concatenate([np.array(data) , 
                    np.expand_dims(np.arange(1 , bulan+1),1)] , axis = -1)
    data_t = torch.tensor(data).to(torch.long)
    Knowgle , kondisi = Knowgle_Base(data_t)
    konvert_tanggal = []
    for i in data : 
        konvert_tanggal.append(f'{int(i[0])}-{int(i[1])}-{int(i[2])}')
    df = pd.DataFrame(data={
        'Tanggal': konvert_tanggal,
        'Harga' : Knowgle[0],
        'Kondisi Saham' : kondisi
    })
    rekomendasi = f'''Saya Menyarankan anda untuk membeli pada tanggal {konvert_tanggal[np.argmin(Knowgle[0])]}
    Dan Menjual Pada Tanggal {konvert_tanggal[np.argmax(Knowgle[0])]}'''
    end = time.time()
    waktu = end - start
    return df, rekomendasi , waktu
        