import numpy as np

arr=[12,32,45,34,77,68,98,76,56,54,39,81,38,33]
array=np.array(arr)

fail_student=array<=33
pass_student=array>33

print("Marks : ",array)

print("fail Student : ",np.sum(fail_student))
print("pass Student : ",np.sum(pass_student))
print("Max marks Student : ",np.max(array))
print("min marks student : ",np.min(array))
print("meadiam marks student : ",np.median(array))