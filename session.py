#DAtos Correctos
Correct_User = "Admin"
Correct_Pass = "5516"
Correct_Code = "777"

#Inicio de Session

usuario = "  "
Contraseña = " "
Codigo = " "
#Verificacion de Ususario
while usuario != Correct_User and Contraseña and Codigo:
    usuario = input("Ingrese el Usuario: ")
    if usuario == Correct_User :

        #Pedir Contraseña
        Contraseña = input("Ingrese su contraseña: ")

        if Contraseña == Correct_Pass :

            #pedir codigo
            Codigo = input("Ingrese el Codigo de Verificacion: ")
            if Codigo == Correct_Code :
                print("Ha Ingresado Correctamente  ^ ^")
            else:
                print("Codigo Incorrecto ❌ ")    
        
        else:
            print("La Contraseña es Incorrecta ❌ ")

    else:
        print("Usuario Incorrecto ❌ ")