def calculate_speed(d, t):
    if t == 0:
        return "Time cannot be zero"
    return d / t  

if __name__== "_main_":
    d = float(input("Enter distance (km): "))
    t = float(input("Enter time (hours): "))
    print("Total Speed =", calculate_speed(d, t), "km/h")