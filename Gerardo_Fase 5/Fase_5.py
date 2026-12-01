CLIENTES = [
    {"ID_del_Cliente": "CLI-001","Duracion_de_la_Sesion": 200,"Numero_de_Clics": 50},
    {"ID_del_Cliente": "CLI-002","Duracion_de_la_Sesion": 60,"Numero_de_Clics": 8},
    {"ID_del_Cliente": "CLI-003","Duracion_de_la_Sesion": 800,"Numero_de_Clics": 600},
    {"ID_del_Cliente": "CLI-004","Duracion_de_la_Sesion": 30,"Numero_de_Clics": 4},
    {"ID_del_Cliente": "CLI-005","Duracion_de_la_Sesion": 8000,"Numero_de_Clics": 10000}
]

def clasificar_compromiso (Duracion_de_la_Sesion, Numero_de_Clics):
    "Clasifica el compromiso del cliente según la duración de la sesión y el número de clics."
    if Duracion_de_la_Sesion > 180 and Numero_de_Clics > 8:
        Compromiso = "Alto"
    elif Duracion_de_la_Sesion < 60 or Numero_de_Clics < 3:
        Compromiso = "Bajo"
    else:
        Compromiso = "Medio"
    return Compromiso
def generar_informe_clientes(data):
    "Genera un informe de compromiso de clientes basado en la duración de la sesión y el número de clics."
    print("\n--- INFORME DE COMPROMISO DE CLIENTES ---")
    for cliente in data:
        try:
            Duracion_de_la_Sesion = cliente['Duracion_de_la_Sesion']
            Numero_de_Clics = cliente['Numero_de_Clics']
            ID_del_Cliente = cliente['ID_del_Cliente']
            Compromiso = clasificar_compromiso(Duracion_de_la_Sesion, Numero_de_Clics)
            print(f"Cliente: {ID_del_Cliente} | Compromiso: {Compromiso}")
        except Exception as e:
            print(f"Error procesando {ID_del_Cliente}: {e}")

if __name__ == "__main__":
    generar_informe_clientes(CLIENTES)