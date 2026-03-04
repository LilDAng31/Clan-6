from datetime import datetime

def obten_hora_y_dia():
    ahora=datetime.now()
    return ahora.hour, ahora.weekday()

def sugerencia_actividad(hora,dia):
    #Revisar si es dia de semanma o Fin de semana
    if  dia >=5: #5 = sabado , 6 = domino, en el codigo se empieza desde 0 por ende 0 = lunes

        #Revisar Hora
        if hora >= 6 and hora < 12:
            return "hacer ejercicio"
        
        else:
            return "Tiempo libre"

    else: # dia laboral

        if hora >= 6 and hora < 18:
            return "Trabajar"
        else:
            return "Descansa"

hora, dia = obten_hora_y_dia()
actividad = sugerencia_actividad(hora, dia)

print("Hora:", hora)
print("Día:", dia)
print("Actividad sugerida:", actividad)        