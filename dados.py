from dados_modulo import rolar_dado
import time


print(" Rolagem de dados ".center(50, "="))

while True:
    print("\Opções:\n[1] -> Dado De 6 Lados\n[2] -> Dado De 8 Lados\n[3] -> Dado De 10 Lados\n[4] -> Dados De 12 Lados\n[5] -> Dados De 20 Lados")
    
    try:
        escolha = int(input("Digite o Número Referente ao Dado: "))
    except ValueError:
        print("Essa escolha não existe! Tente novamente!")
        continue

    print("\nRolando o dado... 🎲")
    time.sleep(5)

    if escolha == 1:
        print(f"🎲 {rolar_dado(6)}\n")
        
    elif escolha == 2:
        print(f"🎲 {rolar_dado(8)}\n")
        
    elif escolha == 3:
        print(f" 🎲 {rolar_dado(10)}\n")
        
    elif escolha == 4:
        print(f" 🎲 {rolar_dado(12)}\n")
        
    elif escolha == 5:
        print(f" 🎲 {rolar_dado(20)}\n")
        
    else:
        print("Esssa escolha não existe! Tente novamente!")


    continuar = input("Deseja Continuar Rolando os dados [s/n] \n")
    
    if continuar == "n":
        print("Encerando o Programa ...")
        break
