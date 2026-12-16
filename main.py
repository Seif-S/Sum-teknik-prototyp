import random as rand
import sqlite3
import datetime

conn = sqlite3.connect('realtime_sensor_data.db')
curs = conn.cursor()

low = (20, 40)
mid = (100, 200)
high = (200, 300)
tempchange = (5, -5)


def main():
    setupDB()
    current = tempsetup(mid)
    while True:
        tempValue = tempSensorTest(mid, current)
        vibrationValue = vibrationSensorTest()
        time = getTime()
        commitDB(tempValue, vibrationValue, time)

def tempsetup(tempRange: tuple):
    return rand.randrange(tempRange[0], tempRange[1])

# get fake temp reading
def tempSensorTest(tempRange: tuple, current: int):
    temp = 0
    while current != temp:
        temp = rand.randrange(tempRange[0], tempRange[1])
        if (temp - current) <= tempchange[0] and (temp - current) >= tempchange[1]:
            current = temp
            print(f"{current} C°")
    return current

# get fake vibration reading
def vibrationSensorTest():
    return 0

# get current time
def getTime():
    now = datetime.datetime.now()
    now.strftime("%H:%M %d/%m/%Y")
    return now

# setup database
def setupDB():
    curs.execute("CREATE TABLE IF NOT EXISTS temperature(id INTEGER PRIMARY KEY, temp INTEGER, time INTEGER)")
    curs.execute("CREATE TABLE IF NOT EXISTS vibration(id INTEGER PRIMARY KEY, vibration INTEGER, time INTEGER)")
    conn.commit()
    return

# commit sensor data
def commitDB(temp: int, vibration: int, time: int):
    curs.execute("INSERT INTO temperature(temp, time) VALUES(?, ?)", (temp, time))
    curs.execute("INSERT INTO vibration(vibration, time) VALUES(?, ?)", (vibration, time))

    conn.commit()
    return

if __name__ == "__main__":
    main()