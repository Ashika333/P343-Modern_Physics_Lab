import matplotlib.pyplot as plt

x=[0.07,0.08,0.1,0.11,0.14,0.17,0.18,0.2,0.26]
y=[0.991,1.233,1.408,1.987,2.098,2.388,2.543,2.824,2.990]
plt.scatter(x,y,marker='o',color='b',label='Measured Data')



x=[0.07,0.08,0.1,0.11,0.14,0.17,0.18,0.2,0.26]
y=[1.127,1.28,1.561,1.697,2.054,2.378,2.48,2.675,3.211]
plt.plot(x,y,linestyle='--',color='r',label='squre root fit from the data')
plt.xlabel('Magnetic field (mT)')
plt.ylabel('Resonance Frequency (Hz)')
plt.legend()
plt.grid()
plt.show()