def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Nie można dzielić przez zero!")
    return a / b
   
print("Witaj w prostym kalkulatorze!")
print("Wybierz operację: (1-4)")
print("1. Dodawanie")
print("2. Odejmowanie")
print("3. Mnożenie")
print("4. Dzielenie")

choice = input("Wprowadź numer operacji (1/2/3/4): ")
a = float(input("Wprowadź pierwszą liczbę: "))
b = float(input("Wprowadź drugą liczbę: "))

if choice == "1":
    print("Wynik: ", add(a, b))
elif choice == "2":
    print("Wynik: ", subtract(a, b))
elif choice == "3":
    print("Wynik: ", multiply(a, b))
elif choice == "4":
    print("Wynik: ", divide(a, b))