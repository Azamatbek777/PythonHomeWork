import numpy as np
from PIL import Image


# ---------- TASK 1 ----------
def f_to_c(f):
    return (f - 32) * 5 / 9


temps = np.array([32, 68, 100, 212, 77])
vec_func = np.vectorize(f_to_c)
celsius = vec_func(temps)

print("Task 1:")
print(celsius)


# ---------- TASK 2 ----------
def power(a, b):
    return a ** b


arr1 = np.array([2, 3, 4, 5])
arr2 = np.array([1, 2, 3, 4])

vec_power = np.vectorize(power)
result = vec_power(arr1, arr2)

print("\nTask 2:")
print(result)


# ---------- TASK 3 ----------
A = np.array([
    [4, 5, 6],
    [3, -1, 1],
    [2, 1, -2]
])

B = np.array([7, 4, 5])

sol = np.linalg.solve(A, B)

print("\nTask 3:")
print("x, y, z =", sol)


# ---------- TASK 4 ----------
A2 = np.array([
    [10, -2, 3],
    [-2, 8, -1],
    [3, -1, 6]
])

B2 = np.array([12, -5, 15])

currents = np.linalg.solve(A2, B2)

print("\nTask 4:")
print("I1, I2, I3 =", currents)


# ---------- IMAGE PART ----------

img = Image.open("images/birds.jpg")
img_arr = np.array(img)

# flip
h_flip = np.fliplr(img_arr)
v_flip = np.flipud(img_arr)

# noise
noise = np.random.randint(0, 50, img_arr.shape, dtype='uint8')
noisy = img_arr + noise
noisy = np.clip(noisy, 0, 255)

# brighten red channel
bright = img_arr.copy()
bright[:, :, 0] = bright[:, :, 0] + 40
bright = np.clip(bright, 0, 255)

# mask center 100x100
masked = img_arr.copy()
h, w, _ = masked.shape

ch = h // 2
cw = w // 2

masked[ch-50:ch+50, cw-50:cw+50] = [0, 0, 0]

# save results
Image.fromarray(h_flip.astype('uint8')).save("h_flip.jpg")
Image.fromarray(v_flip.astype('uint8')).save("v_flip.jpg")
Image.fromarray(noisy.astype('uint8')).save("noisy.jpg")
Image.fromarray(bright.astype('uint8')).save("bright.jpg")
Image.fromarray(masked.astype('uint8')).save("masked.jpg")

print("\nImage tasks done.")
