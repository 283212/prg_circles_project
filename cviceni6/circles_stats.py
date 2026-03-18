import math

def radius_sum(r1, r2):
    return r1 + r2


def euclid_distance(x1, y1, x2, y2):

    a = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    print(a)
    b = math.sqrt(((x2 - x1) ** 2 + (y2 - y1) ** 2))
    print(b)
    return a


def has_intersection(circle_1, circle_2):

    return




if __name__ == "__main__":
    euclid_distance(2, 5, 4, 2)