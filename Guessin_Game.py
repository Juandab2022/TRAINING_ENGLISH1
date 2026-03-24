import random    #IMPORTACIÓN DE LIBRERIA

print("========================")
print("GUESS THE CORRECT NUMBER")    #MOSTRAR MENSAJE
print("========================")
secret = random.randint(1,10)

#APLICACIÓN DE BUCLE WHILE
while True:
    guess = int(input("Guess the number (1-10): "))  #ENTRADA DE DATOS
   
   #APLICACIÓN DE CONDICIONALES
    if guess== secret:
       print("You Won! You chose the correct number!")
       break
    else:
        print("You lost, Try Again")