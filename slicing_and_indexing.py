import numpy as np

# --- Sample Arrays ---
arr_1d = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])

arr_2d = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])


element = arr_1d[3]
print(f"Element at index 3: {element}") 

last_element = arr_1d[-1]
print(f"Last element: {last_element}")


slice1 = arr_1d[2:6]
print(f"Slice [2:6]: {slice1}") 


slice2 = arr_1d[:4]
print(f"Slice [:4]: {slice2}") 

slice3 = arr_1d[::2]
print(f"Slice [::2]: {slice3}") 

reversed_arr = arr_1d[::-1]
print(f"Reversed array: {reversed_arr}") 



