class LinearCongruentGenerator:
    def __init__(self, seed):
        self.state = seed
        self.a = 2569        # Numbers which I typed by moving my hand across the keyboard numberpad.
        self.c = 4321        # Numbers which I typed by moving my hand across the keyboard numberpad.
        self.m = 2**32

    def next(self):
        self.state = (self.a * self.state + self.c) % self.m
        return self.state
    
rng = LinearCongruentGenerator(seed=12345)

rng_list = []
gaussian_list = []
clt_num = 20


# sampling, clt for gaussian.
for i in range(1000000):
    num = 0
    for _ in range(clt_num):
        num += (rng.next() / 2**32)
    gaussian_list.append((num - clt_num / 2) / (clt_num * (1/12))**0.5)
    rng_list.append(rng.next() / 2**32)



import matplotlib.pyplot as plt

plt.hist(rng_list, bins=1000)
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.title("Uniform Histogram")
plt.show()

plt.hist(gaussian_list, bins=1000)
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.title("Gaussian Histogram")
plt.show()


import numpy as np

uniform_arr = np.array(rng_list)
gaussian_arr = np.array(gaussian_list)

mean = np.mean(uniform_arr)
var = np.var(uniform_arr)
std = np.std(uniform_arr)

mean_gaussian = np.mean(gaussian_arr)
var_gaussian = np.var(gaussian_arr)
std_gaussian = np.std(gaussian_arr)


print("Samples:", len(uniform_arr))
print("Mean:", mean)
print("Variance:", var)
print("Std Dev:", std)
print("Gaussian Mean:", mean_gaussian)
print("Gaussian Variance:", var_gaussian)
print("Gaussian Std Dev:", std_gaussian)
