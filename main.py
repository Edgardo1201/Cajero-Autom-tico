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
    
  # --- MENÚ PRINCIPAL ---
    while opcion != 5:
        print("\n--- MENÚ ---")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Ver historial")
        print("5. Salir")

        try:
            opcion = int(input("Selecciona una opción: "))
        except ValueError:
            print("Ingresa un número válido.")
            continue

        # --- OPCIONES ---
        if opcion == 1:
            print(f"Tu saldo actual es: ${saldo}")

        elif opcion == 2:
            try:
                deposito = float(input("Ingrese monto a depositar: "))
                if deposito > 0:
                    saldo += deposito
                    movimientos.append(f"Depósito: +${deposito}")
                    print("Depósito realizado.")
                else:
                    print("Monto inválido.")
            except ValueError:
                print("Ingresa un número válido.")
