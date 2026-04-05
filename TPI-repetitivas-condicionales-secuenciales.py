# # Ejercicio 1 - caja del kiosco
# nombrecliente=input("Por favor ingrese el nombre del ciente: ")
# cantidaddeproductos="a"
# precio="a"
# descuento="p"
# mdescuento=0
# totalsindescunto=0
# totalcondescuento=0
# ahorro=0
# promedioporproducto=0

# while not nombrecliente.isalpha():
#     nombrecliente=input("el nombre debe ser solo letras: ")

# print(f"cliente: {nombrecliente}")

# while not cantidaddeproductos.isdigit():
#     cantidaddeproductos=input("Ingrese la cantidad de productos: ")
# cantidaddeproductos=int(cantidaddeproductos) 

# print(f"cantidad de productos: {cantidaddeproductos}")   


# for i in range (1,cantidaddeproductos+1):
#     precio=input("ingrese el precio: ")
#     while not precio.isdigit():
#         precio=input("El precio debe ser un numero entero: ")
#     descuento=input("tiene descuento? Ingrese S o N: ").upper()
#     while (not descuento=="S") and (not descuento=="N"):
#         descuento=input("tiene descuento? Ingrese S o N: ").upper()
#     if descuento=="S":
#         mdescuento=0.1
#     else:
#         mdescuento=0
#     precio=int(precio)
#     totalsindescunto+=precio
#     totalcondescuento+=precio*(1-mdescuento)
#     ahorro+=precio*mdescuento
#     print(f"Producto {i} - Precio: {precio} Descuento (S/N): {descuento}")

# promedio=totalcondescuento/cantidaddeproductos
# print(f"Total sin descuento: {totalsindescunto}")
# print(f"Total con descuento: {totalcondescuento}")
# print(f"Ahorro: {ahorro}")
# print(f"promedio por producto: {promedio:.2f}")

# Ejercicio 2  — “Acceso al Campus y Menú Seguro”

# usuariocorrecto="alumno"
# clavecorrecta="python123"
# cont=0
# menurep=""
# usuario=""
# clave=""
# longnuevaclave=0
# nuevaclave=""

# while (usuario!=usuariocorrecto or clave!=clavecorrecta) and cont<3:
#     cont+=1
#     usuario=input("Ingrese su usuario: ")
#     clave=input("ingrese su clave: ")
#     if usuario==usuariocorrecto and clave==clavecorrecta:
#         print(f"""intento {cont}/3 usuario:{usuario}
#         clave:{clave}
#         acceso concedido""")
#         break
#     else:
#         print(f"""intento {cont}/3 usuario:{usuario}
#         clave:{clave}
#         error: credenciales invalidas""")
    
# if cont==3 and (usuario!=usuariocorrecto or clave!=clavecorrecta):
#     print("Cuenta bloqueada")
#     quit()
    

# while menurep!=4:
#     menurep=input("ingresa 1. Ver estado de inscripción, 2. Cambiar clave, 3. Mostrar mensaje motivacional, 4. Salir ")
#     if menurep.isdigit()and(1<=int(menurep)<=4):
#         menurep=int(menurep)
#         if menurep==1:
#             print(f"""Opcion{menurep}
#                   estado inscripta""")
#         elif menurep==2:
#             while longnuevaclave<6:
#                 nuevaclave=input("ingrese una nueva clave: ")
#                 longnuevaclave=len(nuevaclave)
#                 if longnuevaclave>=6:
#                     clavecorrecta=nuevaclave
#                     print(f"""Opcion{menurep}
#                     nueva clave:{nuevaclave}
#                     La clave se actualizo correctamente""")
#                 else:
#                     print(f"""Opcion{menurep}
#                     nueva clave:{nuevaclave}
#                     Debe ingresar una clave de 6 caracteres o mas""")
#                     break

#         elif menurep==3:
#             print(f"""Opcion{menurep}
#                   roma no se construyo en un día""")
#         elif menurep==4:
#             (f"""Opcion{menurep}
#                   salir""")
#             break
#     elif menurep.isdigit():
#         print(f"""Opcion {menurep}
#               Error: Opcion fuera de rango""")
#     else:
#         print(f"""Opcion{menurep}
#               Error: ingrese un número válido.""")
        
#  Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)” 

# operador=input("Ingrese nombre de operador: ")
# opcionmenu=""
# dia=""
# paciente=""
# lunes1="libre"
# lunes2="libre"
# lunes3="libre"
# lunes4="libre"
# martes1="libre"
# martes2="libre"
# martes3="libre"
# turnoslibreslunes=0
# turnoslibresmartes=0

# while not operador.isalpha():
#     print("El nombre del operador debe poseer solo letras")
#     operador=input("Ingrese nombre de operador: ")

# while opcionmenu!=5:
    
#     opcionmenu=input("1. Reservar turno, 2. Cancelar turno (por nombre), 3. Ver agenda del día, 4. Ver resumen general, 5. Cerrar sistema: ")
#     while not opcionmenu.isdigit():
#         print("Debe ingresar un numero de 1 a 5")
#         opcionmenu=input("1. Reservar turno, 2. Cancelar turno (por nombre), 3. Ver agenda del día, 4. Ver resumen general, 5. Cerrar sistema: ")
#     opcionmenu=int(opcionmenu)
#     while 1>opcionmenu>2:
#         print("Debe ingresar un numero de 1 a 5")
#         opcionmenu=int(input("1. Reservar turno, 2. Cancelar turno (por nombre), 3. Ver agenda del día, 4. Ver resumen general, 5. Cerrar sistema: "))

#     match opcionmenu:
#         case 1:
#             dia=input("ingresar dia 1 para lunes o 2 para martes: ")
#             while not dia.isdigit():
#                 dia=input("ingresar dia 1 para lunes o 2 para martes: ")
#             dia=int(dia)
#             while 1>dia>2:
#                 dia=int(input("ingresar dia 1 para lunes o 2 para martes: "))
#             paciente=input("ingresar nombre del paciente: ")
#             while not paciente.isalpha:
#                 paciente=input("el nombre debe contener solo letras: ")

#             match dia:
#                 case 1:
#                     if paciente!=lunes1 and paciente!=lunes2 and paciente!=lunes3 and paciente!=lunes4:
#                         if lunes1=="libre":
#                             lunes1=paciente
#                         elif lunes2=="libre":
#                             lunes2=paciente
#                         elif lunes3=="libre":
#                             lunes3=paciente
#                         elif lunes4=="libre":
#                             lunes4=paciente
#                         else:
#                             print("no hay turnos disponibles el lunes")
#                     else:
#                         print("el paciente ya posee un turno ese dia")

                    
#                 case 2:
#                     if paciente!=martes1 and paciente!=martes2 and paciente!=martes3:
#                         if martes1=="libre":
#                             martes1=paciente
#                         elif martes2=="libre":
#                             martes2=paciente
#                         elif martes3=="libre":
#                             martes3=paciente
                        
#                         else:
#                             print("no hay turnos disponibles el martes")
#                     else:
#                         print("el paciente ya posee un turno ese dia")
#         case 2:
#             dia=input("ingresar dia 1 para lunes o 2 para martes: ")
#             while not dia.isdigit():
#                 dia=input("ingresar dia 1 para lunes o 2 para martes: ")
#             dia=int(dia)
#             while 1>dia>2:
#                 dia=int(input("ingresar dia 1 para lunes o 2 para martes: "))
#             paciente=input("ingresar nombre del paciente: ")
#             while not paciente.isalpha:
#                 paciente=input("el nombre debe contener solo letras: ")

#             match dia:
#                 case 1:
#                         if lunes1==paciente:
#                             lunes1=""
#                         elif lunes2==paciente:
#                             lunes2=""
#                         elif lunes3==paciente:
#                             lunes3=""
#                         elif lunes4==paciente:
#                             lunes4=""
#                         else:
#                             print("el paciente no tiene turnos que cancelar el lunes")

                    
#                 case 2:
#                     if paciente!=martes1 and paciente!=martes2 and paciente!=martes3:
#                         if martes1==paciente:
#                             martes1=""
#                         elif martes2==paciente:
#                             martes2=""
#                         elif martes3==paciente:
#                             martes3=""
                        
#                         else:
#                             print("el paciente no tiene turnos que cancelar el martes")

#         case 3:
#             dia=input("ingresar dia 1 para lunes o 2 para martes: ")
#             while not dia.isdigit():
#                 dia=input("ingresar dia 1 para lunes o 2 para martes: ")
#             dia=int(dia)
#             while 1>dia>2:
#                 dia=int(input("ingresar dia 1 para lunes o 2 para martes: "))
            
#             match dia:
#                 case 1:
#                     if lunes1==""or lunes1=="libre":
#                         print("turno 1 libre")
#                     else:
#                         print(f"turno 1 {lunes1}")
#                     if lunes2==""or lunes2=="libre":
#                         print("turno 2 libre")                        
#                     else:
#                         print(f"turno 2 {lunes2}")
#                     if lunes3==""or lunes3=="libre":
#                         print("turno 3 libre")
#                     else:
#                         print(f"turno 3 {lunes3}")
#                     if lunes4==""or lunes4=="libre":
#                         print("turno 4 libre")
#                     else:
#                         print(f"turno 4 {lunes4}")
                            
                    

                    
#                 case 2:
#                     if martes1==""or martes1=="libre":
#                         print("turno 1 libre")
#                     else:
#                         print(f"turno 1 {martes1}")
#                     if martes2==""or martes2=="libre":
#                         print("turno 2 libre")
#                     else:
#                         print(f"turno 2 {martes2}")
#                     if martes3==""or martes3=="libre":
#                         print("turno 3 libre")
#                     else:
#                         print(f"turno 3 {martes3}")


#         case 4:
#             print("lunes")
#             if lunes1==""or lunes1=="libre":
#                 print("turno 1 libre")
#                 turnoslibreslunes+=1
#             else:
#                 print(f"turno 1 {lunes1}")
#             if lunes2==""or lunes2=="libre":
#                 print("turno 2 libre") 
#                 turnoslibreslunes+=1                       
#             else:
#                 print(f"turno 2 {lunes2}")
#             if lunes3==""or lunes3=="libre":
#                 print("turno 3 libre")
#                 turnoslibreslunes+=1
#             else:
#                 print(f"turno 3 {lunes3}")
#             if lunes4==""or lunes4=="libre":
#                 print("turno 4 libre")
#                 turnoslibreslunes+=1
#             else:
#                 print(f"turno 4 {lunes4}")
            
#             print("martes")
#             if martes1==""or martes1=="libre":
#                 print("turno 1 libre")
#                 turnoslibresmartes+=1
#             else:
#                 print(f"turno 1 {martes1}")
#             if martes2==""or martes2=="libre":
#                 print("turno 2 libre")
#                 turnoslibresmartes+=1
#             else:
#                 print(f"turno 2 {martes2}")
#             if martes3==""or martes3=="libre":
#                 print("turno 3 libre")
#                 turnoslibresmartes+=1
#             else:
#                 print(f"turno 3 {martes3}")
            
#             if turnoslibreslunes>turnoslibresmartes:
#                 print("hay mas turnos libres el dia lunes")
#             elif turnoslibreslunes<turnoslibresmartes:
#                 print("Hay mas turnos libres el dia martes")
#             else:
#                 print("hay la misma cantidad de turnos ambos dias")


# Ejercicio 4  — “Escape Room: La Bóveda” 

# energia=100
# tiempo=12
# cerradurasabiertas=0
# alarma=False
# codigoparcial=""
# menu=""
# riesgoalarma1=""
# intentosforzando=0
# letraextra=""



# agente=input("ingresar nombre del agente: ")
# while not agente.isalpha:
#     agente=input("el nombre debe contener solo letras: ")

# while (energia>0 and tiempo>0 and cerradurasabiertas<3) and (not (alarma and tiempo<=3)):
#     menu=input("1. Forzar cerradura 2. Hackear panel 3. Descansar: ")
#     while not menu.isdigit():
#         print("Debe ingresar un numero de 1 a 3")
#         menu=input("1. Forzar cerradura 2. Hackear panel 3. Descanser: ")
#     menu=int(menu)
#     while 1>menu or menu>3:
#             print("Debe ingresar un numero de 1 a 3")
#             opcionmenu=int(input("1. Forzar cerradura 2. Hackear panel 3. Descanser: "))
#     if menu==1:
#         intentosforzando+=1
#     else:
#         intentosforzando=0
#     if intentosforzando>=3:
#         alarma=True
    
       
#     elif menu==1:
#         energia-=20
#         tiempo-=2
#         if alarma==True and tiempo<=3:
#             break
#         else:
#             if energia<=0 or tiempo<=0:
#                 break           
#             elif energia<40:
#                 riesgoalarma1=input("elige un numero del 1 al 3: ")
#                 while not riesgoalarma1.isdigit():
#                     riesgoalarma1=input("elige un numero del 1 al 3: ")
#                 riesgoalarma1=int(riesgoalarma1)
#                 while 1>riesgoalarma1>3:
#                     riesgoalarma1=int(input("elige un numero del 1 al 3: "))
#                 if riesgoalarma1==3:
#                     alarma=True
#                     break
#                 else:
#                     cerradurasabiertas+=1
#             else:
#                 cerradurasabiertas+=1
        
#     elif menu==2:
#         energia-=10
#         tiempo-=3

#         if alarma==True and tiempo<=3:
#             break
#         else:

#             if energia<=0 or tiempo<=0:
#                 break
#             else:
#                 for i in range (4):
#                     letraextra=input("ingrese una letra: ")
#                     lonletraextra=len(letraextra)
#                     while not letraextra.isalpha() or lonletraextra!=1:
#                         letraextra=input("ingrese una letra: ")
#                         lonletraextra=len(letraextra)
#                     codigoparcial=codigoparcial+letraextra
#                     print(codigoparcial)
#                 if len(codigoparcial)>=8:
#                     cerradurasabiertas+=1
#                     codigoparcial=""

#     elif menu==3:
#         tiempo-=1
#         if alarma==True and tiempo<=3:
#             break
#         else:
        
#             if alarma==True:
#                 energia-=10
#             if energia>85:
#                 enegia=100
#             else:
#                 energia+=15
#     if alarma==True:
#         print("Se activo la Alarma")
#     print(f"""energia: {energia}
# tiempo: {tiempo}
# cerraduras abiertas: {cerradurasabiertas}""")

# if alarma==True and tiempo<=3:
#     print("sistema bloqueado - perdiste")

# elif energia<=0 or tiempo<=0:
#     print(" perdiste")

# elif cerradurasabiertas==3:
#     print("Ganaste")

#Ejercicio 5  — “Escape Room:"La Arena del Gladiador"  
intopcion=0
turno=0
vidagladiador = 100  
vidaenemigo = 100  
pocionesvida = 3  
dañobase = 15  
dañobaseenemigo = 12  
TurnoGladiador = True  

print("Bienvenidos a la Arena!!!!")
nombregladiador=input("ingrese su nombre: ")

while not nombregladiador.isalpha():
    nombregladiador=input("Error solo se permiten letras: ")
print("¡¡¡INICIO DEL COMBATE!!!")

print(f"{nombregladiador} (HP: 100) vs Enemigo (HP: 100) | Pociones: {pocionesvida}")
while vidagladiador>0 and vidaenemigo>0:
    
    if TurnoGladiador==True:
        opciongladiador=input("""Elije accion: 
                            1. Ataque Pesado, 
                            2. Ráfaga Veloz, 
                            3. Curar
                            Opcion: """)
        print(f"Opcion: {opciongladiador}")
        longopcion=len(opciongladiador)

        if opciongladiador.isdigit():
            intopcion=int(opciongladiador)
        

        while not (opciongladiador.isdigit() and intopcion<=3 and intopcion>=1) :
            opciongladiador=input("Error! Ingrese una opcion valida: ")
            if opciongladiador.isdigit():
                intopcion=int(opciongladiador)
            

        
        opciongladiador=int(opciongladiador)

        
        if opciongladiador==1:
            print("¡Inicias un ataque pesado!")
            if vidaenemigo>=20:
                vidaenemigo-=dañobase
                print(f"Golpe conectado por {dañobase} puntos de daño")
            else:
                vidaenemigo-=(dañobase*1.5)
                print(f"Golpe critico por {dañobaseenemigo*1.5} puntos de daño")
            

        elif opciongladiador==2:
            print("¡Inicias una ráfaga de golpes!")
            for i in range(3):
                if vidaenemigo>0:
                    vidaenemigo-=5
                    print(" Golpe conectado por 5 de daño ")
                else:
                    break

            

        elif opciongladiador==3:
        
            if pocionesvida>0 and ((vidagladiador+30)<=100):
                vidagladiador+=30
                pocionesvida-=1
                print("Tomas una poscion para curarte")
            elif pocionesvida>0 and ((vidagladiador+30)>100):
                vidagladiador=100
                pocionesvida-=1
                print("Tomas una poscion para curarte")
            else:
                print("Ya no tienes mas posciones de vida!")

          
        
    if vidaenemigo>0 and TurnoGladiador==False:
                vidagladiador-=dañobaseenemigo
                print("¡El enemigo contraataca por 12 puntos!")
    print(f"{nombregladiador} (HP: {vidagladiador}) vs Enemigo (HP: {vidaenemigo}) | Pociones: {pocionesvida}")
    if vidagladiador>0 and vidaenemigo>0:
            print("NUEVO TURNO")
    TurnoGladiador=not TurnoGladiador

if vidagladiador>0:
    print(f"¡VICTORIA! {nombregladiador} ha ganado la batalla")
elif vidagladiador<=0:
    print(f"DERROTA. {nombregladiador} has caido en combate")
        
        












            

                




                






































            

            

      


    









    

        


