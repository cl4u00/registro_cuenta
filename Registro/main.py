import validaciones

def main():
    opcion = "si"
    
    while opcion.lower() == "si":
        print("\n--- Crear cuenta ---")
        
        # Ingreso de nombre y apellidos
        nombre = input("Nombre: ")
        apellido_paterno = input("Ingrese apellido paterno: ")
        apellido_materno = input("Ingrese apellido materno: ")
        
        # Ciclo de validacion del RUT
        while True:
            rut = input("Ingrese RUT: ")
            val = validaciones.existe_RUT(rut)
            if val:
                break
            print("Error: RUT inválido o ya registrado.")
            
        # Ciclo de validacion de la contrasenia
        while True:
            contrasenia = input("Crear contrasenia: ")
            if validaciones.contrasenia_valida(contrasenia):
                break
            print("Error: La contrasenia no cumple los requisitos.")
            
        print("Cuenta creada")
        
        # Registro final de los datos
        validaciones.Registrardatos(nombre, apellido_paterno, apellido_materno, rut, contrasenia)
        
        # Condicion de repeticion
        opcion = input("¿Desea continuar ingresando? (Si/No): ")
        
    print("Fin del programa.")

if __name__ == "__main__":
    main()