# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.

soma_temperaturas = 0
for i in range(5):
    temperatura = float(input(f"Digite a temperatura {i+1}: "))
    soma_temperaturas += temperatura
media = soma_temperaturas / 5

print(f"\nA média das temperaturas é: {media:.2f}°C")
