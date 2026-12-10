import random as rand

low = (20, 40)
mid = (100, 200)
high = (200, 300)
tempchange = (5, -5)

def main():
    tempSensorTest(mid)

def tempSensorTest(tempRange: tuple):
    current = rand.randrange(tempRange[0], tempRange[1])
    while True:
        temp = rand.randrange(tempRange[0], tempRange[1])
        if (temp - current) <= tempchange[0] and (temp - current) >= tempchange[1]:
            current = temp
            print(f"{current} C°")

def vibrationSensorTest():
    pass

if __name__ == "__main__":
    main()