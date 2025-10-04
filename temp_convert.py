def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32

def main():
    temp = float(input("Enter temperature value (number): "))
    unit = input("Enter unit (C / F / K or Celsius / Fahrenheit / Kelvin): ").strip().upper()
    
    if unit in ["C", "CELSIUS"]:
        print(f"{temp:.2f} °C = {celsius_to_fahrenheit(temp):.2f} °F = {celsius_to_kelvin(temp):.2f} K")
    elif unit in ["F", "FAHRENHEIT"]:
        print(f"{temp:.2f} °F = {fahrenheit_to_celsius(temp):.2f} °C = {fahrenheit_to_kelvin(temp):.2f} K")
    elif unit in ["K", "KELVIN"]:
        print(f"{temp:.2f} K = {kelvin_to_celsius(temp):.2f} °C = {kelvin_to_fahrenheit(temp):.2f} °F")
    else:
        print("Invalid unit entered. Please use C, F, or K.")

if __name__ == "__main__":
    main()
