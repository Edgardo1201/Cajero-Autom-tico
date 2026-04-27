# ===== ISRAEL PEREZ =====
# --- LOGIN CON PIN ---
pin = input("Ingrese su PIN: ")

if pin not in usuarios:
    print("PIN incorrecto. Acceso denegado.")
else:
    print("Acceso concedido")

    saldo = usuarios[pin]["saldo"]
    movimientos = usuarios[pin]["movimientos"]
    opcion = 0
    
