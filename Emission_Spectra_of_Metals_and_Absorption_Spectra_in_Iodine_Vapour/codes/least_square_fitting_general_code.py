import numpy as np
import math

def least_sqr_fit(x,y):
    #x=list of x values in experiment
    #y=list of y values in experiment
    n=len(x)
    sum1=0
    sum2=0
    sum3=0
    sum4=0
    xy=[]
    x_sqr=[]
    for i in range(n):
        xy.append(x[i]*y[i])
        x_sqr.append(x[i]**2)
    print("The xy list is:",xy)
    print("The x_sqr table is:",x_sqr)
    
    for i in range(n):
        sum1+=(x[i]*y[i])
        sum2+=x[i]
        sum3+=y[i]
        sum4+=(x[i]**2)
    print("sigma_xy=:",sum1)
    print("sigma_x_sqr=",sum4)
    print("sigma_x=",sum2)
    print("sigma_y=",sum3)
    sum1=n*sum1
    sum4=n*sum4
    a=(sum1-(sum2*sum3))/(sum4-((sum2)**2)) #a is the error in slope
    b=(sum3-(a*sum2))/n   # b is the y intercept

    #Calculating error in slope(a) and the y=intercept(b)
    sum5=0
    for i in range(n):
        sum5+=(y[i]-(a*x[i]+b))**2

    delta_y=math.sqrt(sum5/(n-2))
    delta=sum4-(sum2**2)
    delta_a=delta_y*(math.sqrt(n/delta))
    delta_b=delta_y*(math.sqrt((sum4/n)/delta))

    #Listing the new data
    y_new=[] # where y_new is in list format
    for i in range(n):
        y_new.append(a*x[i]+b)
    y_diff_sqr=[]
    for i in range(n):
        y_diff_sqr.append((y[i]-y_new[i])**2)
    print("The (y-y_new)^2 list is:",y_diff_sqr)
    print("The sum of all (y-Y_new)^2 is:",sum5)
        
    print("slope(a) is:",a)
    print("y-intercept(b) is:",b)
    print("Error in y is:",delta_y)
    print("delta value is:", delta)
    print("Error in slope(a) is:",delta_a)
    print("Error in y-intercept(b) is:",delta_b)

    #The output of this function be the list of new y value=y_new
    return(y_new)

# Enter the x,y values in the fillowing list x1, y1 to perform linear fitting
x1=[]
y1=[]
print(least_sqr_fit(x1,y1))
        
                
        
    

