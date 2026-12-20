import numpy as np
import matplotlib.pyplot as plt
plt.figure()
x1 = np.array([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,
               20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,
               40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,
               60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80])

y1 = np.array([-4,-2,-2,-5,-3,-2,-2,4,12,19,25,28,29,34,35,33,34,36,38,32,
               21,5,-3,-3,4,9,21,34,46,55,60,71,84,81,91,97,91,76,68,49,
               38,29,23,23,24,31,35,51,63,74,91,106,122,133,143,143,142,136,125,122,
               115,105,97,90,87,84,85,88,101,108,115,125,133,144,149,151,156,155,154,151,150])

plt.plot(x1,y1,color='crimson',label='Measured Data')
plt.axvline(x=18, color='b', linestyle='--', linewidth=1.5, label='Peak at 18V')
plt.axvline(x=35, color='b', linestyle='--', linewidth=1.5, label='Peak at 35V')
plt.axvline(x=54, color='b', linestyle='--', linewidth=1.5, label='Peak at 54V')
plt.axvline(x=76, color='b', linestyle='--', linewidth=1.5, label='Peak at 76V')
plt.xlabel("Accelerating Voltage (V)")
plt.ylabel("Collector Current (nA)")
plt.legend()
plt.title("Collector current vs Accelerating voltage")
plt.grid()
plt.show()

plt.figure()

x2 = np.array([0.0,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0,12.0,13.0,14.0,15.0,
               16.0,17.0,18.0,19.0,20.0,21.0,22.0,23.0,24.0,25.0,26.0,27.0,28.0,29.0,
               30.0,31.0,32.0,33.0,34.0,35.0,36.0,37.0,38.0,39.0,40.0,41.0,42.0,43.0,
               44.0,45.0,46.0,47.0,48.0,49.0,50.0,51.0,52.0,53.0,54.0,55.0,56.0,57.0,
               58.0,59.0,60.0,61.0,62.0,63.0,64.0,65.0,66.0,67.0,68.0,69.0,70.0,71.0,
               72.0,73.0,74.0,75.0,76.0,77.0,78.0,79.0,80.0])

y2 = np.array([-0.6,-0.7,-0.5,-0.8,-0.7,-0.3,-0.3,1.0,12.0,14.0,23.0,28.0,27.0,31.0,33.0,36.0,
               36.0,40.0,37.0,33.0,26.0,10.0,1.0,0.0,5.0,12.0,21.0,38.0,43.0,54.0,
               64.0,72.0,76.0,82.0,89.0,89.0,87.0,82.0,64.0,54.0,44.0,36.0,25.0,28.0,
               29.0,31.0,34.0,44.0,58.0,64.0,71.0,84.0,96.0,103.0,107.0,105.0,104.0,100.0,
               91.0,86.0,77.0,72.0,70.0,61.0,58.0,55.0,58.0,60.0,61.0,64.0,67.0,76.0,
               76.0,80.0,86.0,89.0,86.0,86.0,85.0,80.0,82.0])

plt.plot(x2,y2,color='blue',label='Measured Data')
plt.axvline(x=17, color='r', linestyle='--', linewidth=1.5, label='Peak at 17V')
plt.axvline(x=34, color='r', linestyle='--', linewidth=1.5, label='Peak at 34V')
plt.axvline(x=54, color='r', linestyle='--', linewidth=1.5, label='Peak at 54V')
plt.axvline(x=75, color='r', linestyle='--', linewidth=1.5, label='Peak at 75V')
plt.xlabel("Accelerating Voltage (V)")
plt.ylabel("Collector Current (nA)")
plt.legend()
plt.title("Collector current vs Accelerating voltage")
plt.grid()
plt.show()

plt.figure()
x3 = np.array([0.0,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0,12.0,13.0,14.0,15.0,
               16.0,17.0,18.0,19.0,20.0,21.0,22.0,23.0,24.0,25.0,26.0,27.0,28.0,29.0,
               30.0,31.0,32.0,33.0,34.0,35.0,36.0,37.0,38.0,39.0,40.0,41.0,42.0,43.0,
               44.0,45.0,46.0,47.0,48.0,49.0,50.0,51.0,52.0,53.0,54.0,55.0,56.0,57.0,
               58.0,59.0,60.0,61.0,62.0,63.0,64.0,65.0,66.0,67.0,68.0,69.0,70.0,71.0,
               72.0,73.0,74.0,75.0,76.0,77.0,78.0,79.0,80.0])

y3 = np.array([-5.0,-6.0,-3.0,-5.0,-2.0,-4.0,-4.0,8.0,9.0,13.0,15.0,17.0,23.0,25.0,27.0,28.0,
               28.0,26.0,26.0,20.0,11.0,0.0,-7.0,-9.0,0.0,9.0,17.0,28.0,35.0,44.0,
               50.0,58.0,66.0,69.0,74.0,74.0,72.0,62.0,48.0,37.0,27.0,19.0,15.0,17.0,
               18.0,24.0,30.0,43.0,49.0,68.0,85.0,96.0,114.0,125.0,136.0,137.0,137.0,133.0,
               131.0,125.0,119.0,112.0,109.0,102.0,100.0,101.0,106.0,116.0,125.0,141.0,
               156.0,169.0,181.0,200.0,212.0,221.0,224.0,231.0,234.0,240.0,245.0])

plt.plot(x3,y3,color='purple',label='Measured Data')
plt.axvline(x=15, color='r', linestyle='--', linewidth=1.5, label='Peak at 15V')
plt.axvline(x=34, color='r', linestyle='--', linewidth=1.5, label='Peak at 34V')
plt.axvline(x=55, color='r', linestyle='--', linewidth=1.5, label='Peak at 55V')
plt.xlabel("Accelerating Voltage (V)")
plt.ylabel("Collector Current (nA)")
plt.legend()
plt.title("Collector current vs Accelerating voltage")
plt.grid()
plt.show()




