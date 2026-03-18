import matplotlib.pyplot as plt



def load_signal_from_txt(path):
    with open(path, mode="r") as file:
        values = []
        a = []
        for line in file:
            r = line
            print(r)
            a.append(r)
            hodnota = float(line.strip())
            values.append(hodnota)

        return values


load_signal_from_txt("ekg_signal.txt")

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    return sum(values)/len(values)

def plot_signal(values):
    plt.plot(values)
    plt.show()

plot_signal(load_signal_from_txt("ekg_signal.txt"))