import torch 
import pandas as pd 
from torch import nn 
import numpy as np 
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import r2_score, mean_absolute_percentage_error
from tqdm import tqdm
import pickle as pkl 

# ======================================  Model Nya di sini ============================================ 

class Positionals(nn.Module): 
    def __init__(self , drop_rate , Voc , hiddens):
        super().__init__()
        self.embend1 = nn.Embedding(Voc, hiddens)
        self.embend2 = nn.Embedding(Voc , hiddens)
        self.Lout = nn.Sequential(
            nn.LayerNorm(hiddens),
            nn.Dropout(drop_rate)
        )
    def forward(self,x): 
        token = self.embend1(x)
        adds = token 
        return adds

class Encoder1Layer(nn.Module): 
    def __init__(self, voc , drops , n_head , hidden):
        super().__init__()
        self.FFN = nn.LSTM(128 , 128 , 2 , batch_first=True)
        self.Lgate = nn.LayerNorm(hidden)
        self.Posisi = Positionals(drops , voc,hidden)
        self.Outs = nn.Linear(hidden , 1)
        self.dropp = nn.Dropout(drops)
    def forward(self,x): 
        h0 = torch.zeros((2 , x.shape[0], 128))
        c0 = torch.zeros((2 , x.shape[0], 128))
        x = self.Posisi(x)
        x, _ = self.FFN(x , (h0 , c0))
        x = self.dropp(x)
        x = self.Outs(x)
        return x [:,0,:]
    
Models = Encoder1Layer(voc=15000, drops=0.5 , n_head=4 , hidden=128)
Optims = torch.optim.Adam(Models.parameters(), 0.001)
LossF = nn.SmoothL1Loss()
epoch = 20000

# ============================================= Load Data nya ==================================================

Datas_load = pd.read_excel('Mandiri_data.xlsx')
dates = pd.to_datetime(Datas_load['Date'])
Tahun = [pd.Timestamp(dates[i]).year for i in range(len(dates))]
Bulan = [pd.Timestamp(dates[i]).month for i in range(len(dates))]
Hari = [pd.Timestamp(dates[i]).day for i in range(len(dates))]
Datas_load = Datas_load.drop(columns=['Date' , 'High' , 'Low' , 'Volume'])
Datas_load['Tahun'] = Tahun
Datas_load['Bulan'] = Bulan 
Datas_load['Hari'] = Hari

x = Datas_load.drop(columns=['Close']).values
x = torch.tensor(x).long()

y = Datas_load.drop(columns=['Tahun' , 'Bulan' , 'Hari', 'Open']).values
y_norms = MinMaxScaler().fit(y)
#pkl.dump(y_norms , open('minmax.pkl','wb'))
y = y_norms.transform(y)
y = torch.tensor(y).float()
x_train , x_test , y_train, y_test = train_test_split(x,y,train_size=0.5)

# ========================================== Training Testing =================================================

#r2 = []
#Lossh = []
#Models.train()
#for i in tqdm(range(epoch) , "Trains "):
#    Optims.zero_grad()
#    preds = Models(x_train)
#    loss = LossF(preds , y_train)
#    Lossh.append(loss.item())
#    loss.backward()
#    r2s = r2_score(y_train.detach().numpy() , preds.detach().numpy())
#    r2.append(r2s)
#    Optims.step()
#    print(f"Loss {loss.item()} | R2 : {r2s} | Epoch = {i}")
#torch.save(Models.state_dict(),'LSTM_Mandiri.pt')
#np.save('R2_Mandiri2.npy',np.array(r2))
#np.save('Lossfunc_Mandiri2.npy' , np.array(Lossh))
#
#Models.eval()
#preds_tets = Models(x_test)
#real_preds = y_norms.inverse_transform(preds_tets.detach().numpy())
#real_datas = y_norms.inverse_transform(y_test.detach().numpy())
#lossh = mean_absolute_percentage_error(real_datas, real_preds)
#r2sc1 = r2_score(real_datas, real_preds)
#print(lossh , r2sc1)
#print(real_datas, real_preds)