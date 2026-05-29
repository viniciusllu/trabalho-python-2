def converter_celsius_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
if __name__ == "__main__":
    celsius = float(input("Digite a temperatura em Celsius para conversão em Fahrenheit: "))
    resultado = converter_celsius_fahrenheit(celsius)
    print(f"{celsius}°C é igual a {resultado}°F.")