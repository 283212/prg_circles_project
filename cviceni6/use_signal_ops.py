import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [3, 1, 4])
plt.show()

with open("ekg_signal.txt", mode="r") as file:
    content = file.read()