gastos=[]
categorias=[]
opcion=0
aviso=0
contador=0
while opcion != 2 :

    print("-------Menú de gastos-------")
    print("1-Elegir categoria de gastos")
    print("2-Salir")
    opcion=int(input("Elige una opcion (1-2): "))
    while(opcion<1 or opcion>2):
        opcion=int(input("Elige una opcion correcta (1-2): "))
    else:
        if (opcion==1):
            aviso=1
            concepto=input("¿En qué gastaste? (Categoria): ")
            categorias.append(concepto)
            monto= float(input("¿Cuánto gastaste?: "))
            gastos.append(monto)

if(aviso==1):

    print("------- Resumen --------")
    for i in range(len(categorias)):
            print("Categoria:", categorias[i], '| Gastado:', gastos[i])
    print(f"Cargaste {len(categorias)} categorias.")
    print(f"Total gastado: ${sum(gastos)}")
    print("Gracias por usar el progama.")

else:
    print("No cargaste nada.")
    print("Gracias por usar el progama.")



