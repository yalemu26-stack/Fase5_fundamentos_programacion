#sesion de cliente
Mclientes=[]
for i in range(5):
    print("clientes",i+1)
    id_clientes=i+1
    duracion=int(input("ingrese la duracion en segundo"))
    clics=int(input("ingrese el numero de clics"))

    fila=[id_clientes,duracion,clics]
    Mclientes.append(fila)

print("Msesiones")
for fila in Mclientes:
    print(fila)

# funcion de clasificacion de compromiso
#creamos la funion con la duracion,numero de clics y consiciones especificas para poder determinar
#el nivel de compromiso
def clasificarcompromiso(duracion,clics):
    if duracion>180 and clics>8:
        return"alto"
    elif duracion<60 or clics<3:
        return"bajo"
    else:
        return"medio"

#imprimir seresultado
print("tabla de nivel de compromiso")
for fila in Mclientes:
    id_clientes=fila[0]
    duracion=fila[1]
    clics=fila[2]
#crea la variable niveldecompromiso donde se almacenara la clasificacion
#deacuedo a la funcion anteriormente creada
    niveldecompromiso=clasificarcompromiso(duracion,clics)
    print("cliente:", id_clientes,"nivel de compromiso:", niveldecompromiso)
