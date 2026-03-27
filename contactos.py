# Crear un diccionario vacío
contactos = {}

# Agregar datos
contactos["Juan"] = "099111222"
contactos["Maria"] = "098333444"
contactos["Pedro"] = "097555666"

# Mostrar la información
print("Lista de contactos:")
for nombre, telefono in contactos.items():
    print(nombre, ":", telefono)

# Buscar un contacto
buscar = input("Ingresa el nombre a buscar: ")
if buscar in contactos:
    print("Teléfono:", contactos[buscar])
else:
    print("Contacto no encontrado")

# Eliminar un contacto
eliminar = input("Ingresa el nombre a eliminar: ")
if eliminar in contactos:
    del contactos[eliminar]
    print("Contacto eliminado")
else:
    print("No existe ese contacto")

# Mostrar lista final
print("Contactos actualizados:")
for nombre, telefono in contactos.items():
    print(nombre, ":", telefono)
