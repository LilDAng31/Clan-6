
Ingresos = float(input("Ingrese sus Ingresos Mensuales: "))
Gastos = float(input("Ingrese sus Gastos Mensuales: "))

def evaluar_finazas(Ingresos,Gastos):
    ahorro = Ingresos - Gastos

    if ahorro > 0:
        print(f"Puedes ahorrar ${ahorro:.2f}, buen trabajo ")
    elif ahorro == 0:
            print("No estas ahorrando, pero tampoco Tienes perdidas")
    else:
         print(f"Tienes un defici de ${abs(ahorro):.2f}. Necesitas Reducir Gastos. ")

evaluar_finazas(Ingresos,Gastos)             