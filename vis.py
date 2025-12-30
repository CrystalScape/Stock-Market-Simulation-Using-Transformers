import matplotlib.pyplot as plt 
import seaborn as snb 
import pandas as pd 

snb.set_theme(style='whitegrid')

Datas_load = pd.read_excel('Mandiri_data.xlsx')
Datas_load = Datas_load.dropna()
Datas_load_dates = pd.to_datetime(Datas_load['Date'])
years = [pd.Timestamp(Datas_load_dates[i]).year for i in range(len(Datas_load_dates))]
month = [pd.Timestamp(Datas_load_dates[i]).month for i in range(len(Datas_load_dates))]
day = [pd.Timestamp(Datas_load_dates[i]).day for i in range(len(Datas_load_dates))]

Datas_load = Datas_load.drop(columns=['Date' , 'High' , 'Low' , 'Volume'])
Datas_load['year'] = years
Datas_load['month'] = month
Datas_load['day'] = day

Datas_load.to_excel('Diolah..xlsx', index=False)

#Q1 = Datas_load['Close'].quantile(0.25)
#Q2 = Datas_load['Close'].quantile(0.75)
#iqr = Q2 - Q1
#up = Q2 + 1.5 *iqr
#dwn = Q1 - 1.5 * iqr
#Datas_load['Close'] = Datas_load['Close'].clip(dwn ,up)
#
#Q1 = Datas_load['Open'].quantile(0.25)
#Q2 = Datas_load['Open'].quantile(0.75)
#iqr = Q2 - Q1
#print(iqr)
#up = Q2 + 1.5 *iqr
#dwn = Q1 - 1.5 * iqr
#Datas_load['Open'] = Datas_load['Open'].clip(dwn ,up)
    

fig,ax = plt.subplots(1,2 , figsize = (10,5))

ax[1].set_title('Open | Bank Mandiri')
snb.boxplot(Datas_load , x = 'year' , y = 'Open', color = 'b', ax=ax[1])
ax[1].set_ylabel("Open Value")
ax[1].set_xlabel("Year")

ax[0].set_title('Close | Bank Mandiri')
snb.boxplot(Datas_load , x = 'year' , y = 'Close', color = 'r', ax=ax[0])
ax[0].set_ylabel("Close Value")
ax[0].set_xlabel("Year")

fig.tight_layout()
plt.show()

#def take(dates, datas): 
#    d = dict()
#    op = []
#    cl = []
#    dy = []
#    for i in range(len(datas)): 
#        if datas['year'][i] == dates : 
#            op.append(datas['Open'][i])
#            cl.append(datas['Close'][i])
#            dy.append(datas['day'][i])
#    d['open'] = op
#    d['close'] = cl
#    d['days'] = dy
#    return d

#print(take(2015 , Datas_load))

#f,ax = plt.subplots(figsize=(5,10))
#snb.despine(f, left=True , bottom=True)
#clus = ['Open' , 'Close']
#snb.lineplot(data=take(2015 , Datas_load),x='days', y = 'close', label = '2015')
#snb.lineplot(data=take(2016 , Datas_load),x='days', y = 'close', label = '2016')
#snb.lineplot(data=take(2017 , Datas_load),x='days', y = 'close', label = '2017')
#snb.lineplot(data=take(2018 , Datas_load),x='days', y = 'close', label = '2018')
#snb.lineplot(data=take(2019 , Datas_load),x='days', y = 'close', label = '2019')
#snb.lineplot(data=take(2020 , Datas_load),x='days', y = 'close', label = '2020')
#snb.lineplot(data=take(2021 , Datas_load),x='days', y = 'close', label = '2021')
#snb.lineplot(data=take(2022 , Datas_load),x='days', y = 'close', label = '2022')
#snb.lineplot(data=take(2023 , Datas_load),x='days', y = 'close', label = '2023')
#snb.lineplot(data=take(2024 , Datas_load),x='days', y = 'close', label = '2024')
#snb.lineplot(data=take(2025 , Datas_load),x='days', y = 'close', label = '2025')
#plt.title('Partial Close Signal | Bank Mandiri')
#plt.show()
#
#snb.despine(f, left=True , bottom=True)
#snb.lineplot(data=take(2015 , Datas_load),x='days', y = 'open', label = '2015')
#snb.lineplot(data=take(2016 , Datas_load),x='days', y = 'open', label = '2016')
#snb.lineplot(data=take(2017 , Datas_load),x='days', y = 'open', label = '2017')
#snb.lineplot(data=take(2018 , Datas_load),x='days', y = 'open', label = '2018')
#snb.lineplot(data=take(2019 , Datas_load),x='days', y = 'open', label = '2019')
#snb.lineplot(data=take(2020 , Datas_load),x='days', y = 'open', label = '2020')
#snb.lineplot(data=take(2021 , Datas_load),x='days', y = 'open', label = '2021')
#snb.lineplot(data=take(2022 , Datas_load),x='days', y = 'open', label = '2022')
#snb.lineplot(data=take(2023 , Datas_load),x='days', y = 'open', label = '2023')
#snb.lineplot(data=take(2024 , Datas_load),x='days', y = 'open', label = '2024')
#snb.lineplot(data=take(2025 , Datas_load),x='days', y = 'open', label = '2025')
#plt.title('Partial Open Signal | Bank Mandiri')
#plt.show()
#
#snb.despine(f, left=True , bottom=True)
#snb.lineplot(data=Datas_load,x='year', y = 'Open', label = 'Open')
#snb.lineplot(data=Datas_load,x='year', y = 'Close', label = 'Close')
#plt.title('Simultan Close & Open Signal (2015-2025) | Bank Mandiri')
#plt.show()
