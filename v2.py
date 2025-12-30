import seaborn as sb 
import numpy as np 
import matplotlib.pyplot as plt

britr2 = np.load('R2_BRI2.npy')
britLoss = np.load('Lossfunc_BRI2.npy')
bcatr2 = np.load('R2_BCA2.npy')
bcatLoss = np.load('Lossfunc_BCA2.npy')
mantr2 = np.load('R2_Mandiri2.npy')
mantLoss = np.load('Lossfunc_Mandiri2.npy')

plt.title('R2 Score LSTM')
plt.plot(britr2, label = 'BRI')
plt.plot(bcatr2 , label = 'BCA')
plt.plot(mantr2, label = 'Mandiri')
plt.scatter(x = britr2[np.argmax(britr2)] , y = britr2[np.argmax(britr2)], label = f'BRI maxvalue = {britr2[np.argmax(britr2)]}')
plt.scatter(x = bcatr2[np.argmax(bcatr2)] , y = bcatr2[np.argmax(bcatr2)], label = f'BCA maxvalue = {bcatr2[np.argmax(bcatr2)]}')
plt.scatter(x = mantr2[np.argmax(mantr2)] , y = mantr2[np.argmax(mantr2)], label = f'Mandiri maxvalue = {mantr2[np.argmax(mantr2)]}')
plt.legend()
plt.show()

plt.title('Loss Transformers')
plt.plot(britLoss, label = 'BRI')
plt.plot(bcatLoss , label = 'BCA')
plt.plot(mantLoss, label = 'Mandiri')
plt.scatter(x = britLoss[np.argmin(britLoss)] , y = britLoss[np.argmin(britLoss)], label = f'BRI minval = {britLoss[np.argmin(britLoss)]}')
plt.scatter(x = bcatLoss[np.argmin(bcatLoss)] , y = bcatLoss[np.argmin(bcatLoss)], label = f'BCA minval = {bcatLoss[np.argmin(bcatLoss)]}')
plt.scatter(x = mantLoss[np.argmin(mantLoss)] , y = mantLoss[np.argmin(mantLoss)], label = f'Mandiri minval = {mantLoss[np.argmin(mantLoss)]}')
plt.legend()
plt.show()