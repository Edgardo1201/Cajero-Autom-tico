# Cajero-Autom-tico

Cajero Automático en Python

Este proyecto es una simulación básica de un cajero automático (ATM) desarrollado en Python. Permite a los usuarios iniciar sesión con un PIN y realizar operaciones bancarias simples como consultar saldo, depositar, retirar dinero y ver el historial de movimientos.

Autores
Israel Perez
Maria Corno
Edgardo miranda
Edmanuel cruz
Funcionalidades

El sistema incluye las siguientes opciones:

Inicio de sesión con PIN
El usuario debe ingresar un PIN válido.
Si el PIN no existe, se deniega el acceso.
Menú principal
Una vez dentro, el usuario puede elegir entre:
- Consultar saldo
-Depositar dinero
-Retirar dinero
-Ver historial de movimientos
-Salir del sistema
Gestión de saldo
Los depósitos aumentan el saldo.
Los retiros disminuyen el saldo (si hay fondos suficientes).
Historial de movimientos
Se guarda cada depósito o retiro realizado.
Se muestra una lista de transacciones.
 Estructura del Programa

El programa trabaja con una estructura tipo diccionario llamada usuarios, donde cada usuario tiene:

usuarios = {
    "1234": {
        "saldo": 1000,
        "movimientos": []
    }
}
Cómo ejecutar
Asegúrate de tener Python instalado.
Guarda el código en un archivo, por ejemplo:
cajero.py
Ejecuta en la terminal:
python cajero.py
Validaciones implementadas
Control de errores con try/except para evitar entradas inválidas.
Verificación de saldo antes de permitir retiros.
Validación de montos positivos para depósitos y retiros.
Posibles mejoras
Implementar múltiples usuarios con registro.
Ocultar el PIN al escribirlo.
Interfaz gráfica (GUI).
Guardar datos en archivos o base de datos.
Agregar límite de intentos de PIN.
Notas
Este proyecto es educativo y no debe usarse en entornos reales sin medidas de seguridad avanzadas.
El saldo solo se actualiza en memoria mientras el programa está en ejecución.
