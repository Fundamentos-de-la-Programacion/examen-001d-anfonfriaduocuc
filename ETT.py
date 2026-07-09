#============================================================
#EXAMEN TRANSVERSAL FORMA D RUTAEXPRESS
#============================================================
#PARTE MENU Y LEER OPCION
def mostrar_menu():
    print()
    print("="*10,"MENÚ PRINCIPAL","="*10)
    print("1. Asientos por ciudad de origen")
    print("2. Búsqueda de recorridos por rango de precio")
    print("3. Actualizar precio de recorrido")
    print("4. Agregar recorrido")
    print("5. Eliminar recorrido")
    print("6. Salir")
    print("="*36)
#ESTA PARTE ES MAS QUE NADA HACER PRINT PARA QUE EL MENU MOSTRADO QUEDE TAL CUAL ESTA EN LAS INDICACIONES DEL PROGRAMA EXIGIDAS POR LA EMPRESA DE TRANSPORTE 'RutaExpress'.  
def leer_opcion():
    try:
        opcion = int(input("Ingrese una opción: "))
    except ValueError:
        return -1
    if 1 <= opcion <= 6:
        return opcion
    return -1
#LUEGO DE HACER EL MENU NOS FIJAMOS QUE SON 6 OPCIONES LAS QUE TIENE ESTE, POR LO CUAL OCUPANDO EL TRY Y EL EXCEPT ANULAMOS LA POSIBILIDAD DE QUE EL ERROR SEA DEL SISTEMA Y LO DIRIJIMOS NOSOTROS.
#AL COLOCAR INT EN OPCION NOS VEMOS VULNERADOS A QUE SI EL USUARIO ESCRIBE UN STR, FLOAT, NUM FUERA DEL RANGO DEL 1 AL 6, ETC CUBRIMOS ESO CON EL -1 PORQUE SI NO ESTA DENTRO DE NUESTRO RANGO PASA A SER -1 Y SI NO ES UN ENTERO IGUAL PASA A SER -1.
#LA UNICA FORMA DE QUE SALGA OPCION BIEN ES INGRESANDO UN NUMERO ENTRE EL 1 AL 6.
#============================================================
#BUSCAR
def buscar_codigo(codigo,diccionario):
    for clave in diccionario:
        if clave.upper() == codigo.upper():
            return True
        return False
#============================================================
#VALIDACIONES DE LOS CAMPOS (OPCION 4 FUNDAMENTAL)
def validar_origen(origen):
    return origen.strip() != ""
#AQUI ESTAMOS VALIDANDO EL ORIGEN, PERO COMO EL ENUNCIADO NOS PIDE 'No debe contener solo espacios en blanco ni estar vacío' NO NOS PIDE HACER PRINT CON LOS ERROR SINO SOLO VALIDAR POR ESO...
#CON EL RETURN ORIGEN.STRIP() != "" ESTAMOS VERIFICANDO QUE NO TENGA ESPACIOS NI ESTE EN BLANCO RETORNANDO TRUE O FALSE DEPENDIENDO DE SI CUMPLE O NO NUESTRA CONDICION.
def validar_destino(destino):
    return destino.strip() != ""
#LO MISMO CON DESTINO
def validar_distancia_km(km):
    return km > 0
#AQUI ES DISTINTO PORQUE EL REQUISITO ES 'Número entero mayor que cero' POR ESO NUESTRO RETURN ES KM > 0 RETORNANDO TRUE O FALSE DEPENDIENDO SI CUMPLE O NO.
def validar_tipo_bus(bus):
    return bus in ("normal","semi-cama","cama")
#LOS BUS, SERVICIO Y WIFI OCUPAN EL IN Y ENTRE PARENTESIS LO QUE EXIGIMOS EN ESTE CASO ("normal","semi-cama","cama") EN LOS DEMAS SUS PROPIOS REQUERIMIENTOS, PERO PROCESO MUY SIMILAR
def validar_servicio(servicio):
    return servicio in ("dia","noche")
#MUY SIMILAR A BUS
def validar_tiene_wifi(wifi):
    return wifi in ("s","n")

def validar_precio(precio):
    return precio > 0
#MISMO QUE EN KM
def validar_asientos(asientos):
    return asientos >= 0
#ACA HAY UN PASO EXTRA DEBIDO QUE NOS PIDE 'Número entero mayor o igual a cero' POR ESO EL >= 0 
#============================================================
#OPCION 6
def salir():
    print("Programa finalizado.")
#ESTO ES SOLAMENTE UNA FUNCION QUE IMPRIME EL MENSAJE SOLICITADO EN LA OPCION 6 'El ciclo del menú se detiene y el programa finaliza mostrando el mensaje: "Programa finalizado."'
#============================================================
#PROGRAMA PRINCIPAL
#ESTA ES LA COLUMNA DEL CODIGO, COMENZAMOS CREANDO LA FUNCION MAIN
def main():
    recorridos = {'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'día', True],
                  'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
                  'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'día', False],
                  'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'día', True],
                  'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
                  'R006': ['Santiago', 'Rancagua', 90, 'normal', 'día', True],}
    venta = {'R001': [7990, 20],
             'R002': [25990, 0],
             'R003': [1990, 35],
             'R004': [12990, 8],
             'R005': [18990, 3],
             'R006': [4990, 12],}
    #AÑADIMOS LOS DICCIONARIOS 'recorridos' y 'venta' A NUESTRO MAIN PARA ASI ESTEN DISPONIBLES SIEMPRE EN NUESTRO CODIGO
    opcion = 0 #COMIENZA OPCION EN 0 PARA QUE ENTRE A NUESTRO CICLO WHILE
    while opcion != 6:# MIENTRAS OPCION SEA DISTINTO DE 6 EL PROGRAMA VA A CORRER
        mostrar_menu()#MOSTRAMOS EL MENU GRACIAS A QUE LLAMAMOS A LA FUNCION
        opcion = leer_opcion()#INGRESAMOS EL INPUT DEL USUARIO Y CON LA FUNCION 'leer_opcion()' LA RECIBE Y CORRE
        match opcion: #OCUPAMOS EL MATCH OPCION PARA PODER MOVERNOS EN NUESTRO PROGRAMA DEPENDIENDO DE LA OPCION DEL USUARIO
            case 1:pass
            case 2:pass
            case 3:pass
            case 4:pass
            case 5:pass
            case 6:
                salir()#AL LLAMARLA NOS IMPRIME "Programa finalizado." Y LUEGO EL BREAK ROMPE EL CICLO FINALIZANDO NUESTRO PROGRAMA
                break
            case -1:#EN LA DEF leer_opcion() COLOCAMOS QUE SI NO CUMPLIA LOS REQUERIMIENTOS CAIA EN -1 POR ESO SI EL USUARIO INGRESA MAL EL PROGRAMA IMPRIME ESE MENSAJE Y VUELVE A DAR OTRA VUELTA AL CICLO
                print("Error: Debe ingresar una opción válida.")
#============================================================
#CORRER EL PROGRAMA PRINCIPAL
main()
#============================================================
