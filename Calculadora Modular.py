def suma(a,b):
    return a+b
def resta(a,b):
    return a-b
def multiplicacion(a,b):
    return a*b
def division(a,b):
    try:
        resultado= a/b
    except ZeroDivisionError:
        print("divison por cero")
        return None
    else:
        return a/b
def menu_principal():
    print("CALCULADORA MODULAR")
    while True:
        a=float(input("Ingrese el primer valor: "))
        b=float(input("Ingrese el segundo valor:"))
        operacion=int(input(f"Operaciones disponibles:\nsuma-{1}\nresta-{2}\nmultiplicación-{3}\n(división)-{4}\nElija una: "))
        try:
            if operacion==1: resultado=suma(a,b)
            elif operacion==2: resultado=resta(a,b)
            elif operacion==3: resultado=multiplicacion(a,b)
            elif operacion==4: resultado=division(a,b)
            else:
                print("Operación incorrecta")
                continue
        except ValueError:
            print("Error, datos incorrectos")
            continue
        if resultado is not None:
                print(f"el resultado es,{resultado}")
        reintento=(input("¿Desea realizar otra operación?\n(s/n): "))
        if reintento!="s":
            print("Fin")
            break

menu_principal()