# ===============================
# Greeting Function
# ===============================
def greet(name):
    print("Wah gwan " + name)


# ===============================
# Sum of Two Numbers
# ===============================
def sum_2_Numbers(num1, num2):
    ans = num1 + num2
    print("sum is equal to: " + str(ans))


greet("Tyrese")
sum_2_Numbers(6, 12)


# ===============================
# Even / Odd Checker
# ===============================
def isEven(num):
    if num % 2 == 0:
        print(str(num) + " is even.")
    else:
        print(str(num) + " is odd.")


isEven(5)
isEven(10)
isEven(34)
isEven(1645)


# ===============================
# Body Temperature Check
# ===============================
def vitals(temp, unit):
    if unit == "C":
        if temp < 35:
            print("Hypothermic")
        elif temp > 38:
            print("Hyperthermic")
        else:
            print("Normal")

    elif unit == "F":
        if temp < 95:
            print("Hypothermic")
        elif temp > 100.4:
            print("Hyperthermic")
        else:
            print("Normal")


vitals(35, "F")
vitals(22, "C")
vitals(105, "F")


# ===============================
# Temperature Check (with conversion)
# ===============================
def temp_check(temperature, units):
    if units.upper() == "F":
        temperature = (temperature - 32) * 5 / 9

    if temperature < 35:
        print("Hypo")
    elif temperature > 38:
        print("Hyper")
    else:
        print("Normal")


temp_check(35, "F")
temp_check(39, "C")


# ===============================
# Resistors in Parallel
# ===============================
def res_parallel(r1, r2, r3):
    eq_res = 1 / (1 / r1 + 1 / r2 + 1 / r3)
    print(round(eq_res, 3))


res_parallel(120, 360, 240)


# ===============================
# Lists & Loops
# ===============================
things = [1, 12, "cat", True, [23, 2]]

for thing in things:
    print(thing)


# ===============================
# Print All Elements in a List
# ===============================
def greet(name):
    print("wah gwan " + name)

def print_all_the_things(arr):
    for element in arr:
        print(element)


names = ["Tyrese", "Phillip", "Raynor", "Tyana", "Jhanelle", "Jonathan"]
print_all_the_things(names)
