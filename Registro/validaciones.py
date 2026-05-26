import re

# Simulamos una base de datos temporal con una lista
ruts_registrados = ["11111111-1", "22222222-2"] 

def existe_RUT(rut):
    # Validar formato: 7 u 8 numeros, un guion y numero o K (ej: 12345678-9)
    patron = r"^\d{7,8}-[0-9Kk]$"
    if not re.match(patron, rut):
        print("Formato incorrecto. Debe ser sin puntos y con guion.")
        return False
    
    # Validar que no exista previamente
    if rut in ruts_registrados:
        print("Este RUT ya tiene una cuenta registrada.")
        return False
        
    return True

def contrasenia_valida(contrasenia):
    # Validar seguridad
    if len(contrasenia) < 8:
        print("La contrasenia debe tener al menos 8 caracteres.")
        return False
    if not any(char.isdigit() for char in contrasenia):
        print("La contrasenia debe contener al menos un numero.")
        return False
    if not any(char.isalpha() for char in contrasenia):
        print("La contrasenia debe contener al menos una letra.")
        return False
        
    return True

def Registrardatos(nombre, apellido_p, apellido_m, rut, contrasenia):

    # Validar que los nombres solo contengan letras
    if not nombre.isalpha() or not apellido_p.isalpha() or not apellido_m.isalpha():
        print("Error: Los nombres y apellidos solo deben contener letras. Registro cancelado.")
        return
        
    # Guardar en la "base de datos"
    ruts_registrados.append(rut)
    print("\n=== REGISTRO EXITOSO ===")
    print(f"Usuario: {nombre.capitalize()} {apellido_p.capitalize()} {apellido_m.capitalize()}")
    print(f"RUT asociado: {rut}")
    print("========================\n")