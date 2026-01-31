#January 30, 2026......

# ===============================
# Section 1
# ===============================
device_name = "ESP32"
samples = 10
voltage = 3.3
readings = [12, 15, 9, 20] 

print(device_name)
print(samples)
print(voltage)
print(readings)


# ===============================
# Section 2 
# #1 Battery level checker
# ===============================

def Battery_level_checker(percent):
    if (percent < 20):
        print("Low Battery")
    elif(20 <= percent <= 80):
        print("OK")
    elif percent > 80:
        print("Full")
Battery_level_checker(10)
Battery_level_checker(50)
Battery_level_checker(90)
Battery_level_checker(15)


# ===============================
# #2 Flag out-of-range sensor values
# ===============================
def flag_temps(temps):
    for temp in temps:
        if temp > 37.5:
            print(str(temp) + " -> HIGH")
        else:
            print(str(temp) + " -> OK")
            
temps = [36.5,37.2,38.1,35.8,39.0]
flag_temps(temps)


# ===============================
# #3 Find the highest reading
# ===============================
def print_max(readings):
    max_val = readings[0]

    for value in readings:
        if value > max_val:
            max_val = value

    print("Max reading = " + str(max_val))

readings = [2.9,3.1,3.0,2.8]
print_max(readings)  

# ===============================
# #4 Average of readings
# ===============================
def print_average(readings):
    total = 0

    for value in readings:
        total += value

    average = total / len(readings)
    print("Average = " + str(average))


readings = [12, 15, 9, 20, 14]
print_average(readings)

