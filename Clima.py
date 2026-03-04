def Sugerir_Ropa(Temperatura, Esta_lloviendo):
    Sugerencia = [] #Guardamos las Sugerencias en una lista para mayor comodidad

    #Evaluacion de la temperatura
    if Temperatura < 15:
        Sugerencia.append("Usa Abrigo")
    elif Temperatura <= 25:
        Sugerencia.append("Usa Ropa Comoda")
    else:
        Sugerencia.append("Usa Ropa Ligera ")

    #Revisamos si esta lloviendo
    if Esta_lloviendo:
        Sugerencia.append("Usa Paraguas")
    return Sugerencia

#Programa Principal
def main():
    Temperatura = float(input("Ingrese la temperatura del Dia de Hoy: "))

    lluvia = input("esta lloviendo? (Si/No): ").lower()

    Esta_lloviendo = lluvia == "si"

    Recomendaciones = Sugerir_Ropa(Temperatura, Esta_lloviendo)


    #Mostrar Resultado
    print("\nRecomendaciones:")
    for r in Recomendaciones:
        print(" ",r)


main()
