# ============================================================
#  ADIVINA EL NÚMERO — versión inicial (Python)
#  Módulo: Sistemas de Control de Versiones — Git & GitHub
#  Este archivo lo entrega el facilitador en la Jornada 2.
#  Tu misión NO es programarlo: es VERSIONARLO con Git.
# ============================================================
import random

def jugar():
    print("=== ADIVINA EL NÚMERO ===")
    secreto = random.randint(1, 100)
    intentos = 7
    intentos_usados = 0
    print("He pensado un número entre 1 y 100.")
    print(f"Tienes {intentos} intentos. ¡Suerte!\n")

    while intentos > 0:
        intentos_usados += 1
        try:
            numero = int(input("Tu número: "))
        except ValueError:
            print("⚠ Eso no es un número. Intenta de nuevo.")
            continue

        if numero == secreto:
            print("\n🎉 ¡GANASTE! Adivinaste el número secreto.")        
            print(f"Utilizaste {intentos_usados} intentos")
            puntos = intentos * 10
            print(f"Puntos: {puntos}")
            print("Esto es un print de prueba")
            print("Este otro tambien")
            print("¡Gracias por participar!")
            return
        elif numero < secreto:
            print("El secreto es MAYOR ⬆")
        else:
            print("El secreto es MENOR ⬇")

        intentos -= 1
        print(f"Te quedan {intentos} intento(s).\n")

    print(f"💀 Sin intentos. El número era {secreto}. ¡Juega otra vez!")
    print(f"Utilizaste {intentos_usados} intentos")
    print("¡Gracias por participar!")

def menu():
    while True:
        print("""
        ========== Menu ==========
        0.Salir 
        1.Jugar
        """)

        opcion = input("Elige una opcion: ")
        
        if opcion == "0":
            print("Programa finalizado")
            break
        elif opcion == "1":
            jugar()
        else:
            print("ELige una opcion valida")
            
            #continue
        

if __name__ == "__main__":
    menu()

# Ideas para tus commits 2 y 3 (elige cambios pequeños y claros):
#  - Cambia los intentos de 5 a 7 y ajusta el mensaje inicial.
#  - Agrega un mensaje de despedida al final de la partida.
#  - Muestra cuántos intentos usó el jugador al ganar.
#  - Crea un README.md presentando el juego.
