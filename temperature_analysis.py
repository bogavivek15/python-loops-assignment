import numpy as np
import time


#TASK-1

temps_celsius = np.array([22, 25, 28, 24, 26])
print(f"Celsius: {temps_celsius}")

fahrenheit=temps_celsius*1.8+32
	
print(f"Fahrenheit: {fahrenheit}")
average_fahrenheit=np.mean(fahrenheit)
print(f"Average Fahrenheit: {average_fahrenheit}")

#TASK-2

arr=np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
print("Shape :",np.shape(arr))
print("Total elements :",len(arr))
print("Highest score :",np.max(arr))
print("Lowest score :",np.min(arr))
print("Range :",np.max(arr)-np.min(arr))


#TASK-3

sum1=0
start_array=time.time()
arr1=np.arange(1,50001)
for each in arr1:
	sum1+=each
end_array=time.time()
duration1=end_array-start_array


sum2=0
start_list=time.time()
arr2=list(range(1,50001))
for each in arr2:
	sum2+=each
end_list=time.time()
duration2=end_list-start_list

print(f"Numpy sum :{sum1}")
print(f"Python sum :{sum2}")
print(f"Numpy time :{duration1:.4f}")
print(f"Python time:{duration2:.4f}")

if duration1>duration2:
	speed=duration1/duration2
	print(f"Numpy is :{speed:.1f}x faster")
else:
	speed=duration2/duration1
	print(f"List is :{speed:.1f}x faster")