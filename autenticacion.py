def crear_cuenta(lista_usuarios):
    # Pedir nombre y appellido
    nombre_usuario_nuevo = input("Ingrese su nombre: ")
    apellido_usuario_nuevo = input("Ingrese su apellido: ")
    carnet_usuario_nuevo = input("Ingrese su número de carnet: ")
    correo_usuario_nuevo = input("Ingrese su correo: ")
    contrasena_usuario_nuevo = input("Ingrese su contraseña: ")

    usuario = {
        "nombre_usuario": nombre_usuario_nuevo,
        "apellido_usuario": apellido_usuario_nuevo,
        "carnet_usuario": carnet_usuario_nuevo,
        "correo_usuario": correo_usuario_nuevo,
        "contrasena_usuario": contrasena_usuario_nuevo,
        "rol_usuario": "cliente"
    }

    lista_usuarios.append(usuario)
    print("Se registro exitosamente el nuevo usuario")

def iniciar_sesion(lista_usuarios):
    numero_carnet_inicio = input("Digite su número de carnet: ")

    usuario_encontrado = None
    for usuario in lista_usuarios:
        if usuario["carnet_usuario"] == numero_carnet_inicio:
            usuario_encontrado = usuario
            break

    if usuario_encontrado is None:
        print("El número de carnet que digitaste no existe")
        return None

    contrasena_inicio = input("Digite su contraseña: ")
    if usuario_encontrado["contrasena_usuario"] == contrasena_inicio:
        print("Sesión iniciada")
        return usuario_encontrado["rol_usuario"], usuario_encontrado["carnet_usuario"]
    else:
        print("Contraseña incorrecta")
        return None