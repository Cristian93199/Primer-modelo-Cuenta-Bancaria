# Tarea Semana 2.
# Estudiante: Cristian Mauricio Ortiz Bermeo
# Docente: Ing. Julio César Hurtado Jerves
# Paralelo: D

# Defino la clase CuentaBancaria
class CuentaBancaria:
    # Inicializo los atributos de la cuenta
    def __init__(self, titular, numero_cuenta, saldo_inicial=0.0):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial  #  por defecto el saldo Inicial es 0

    # Método 1: Muestro los datos de la cuenta
    def mostrar_informacion(self):
        print("-" * 40)
        print(f"Titular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Saldo actual: ${self.saldo:.2f}")
        print("-" * 40)

    # Método 2: Deposito dinero
    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f" Depósito exitoso: ${monto:.2f}")
        else:
            print(" El monto a depositar debe ser mayor a cero.")

    # Método 3: Retiro dinero
    def retirar(self, monto):
        if monto <= 0:
            print(" El monto a retirar debe ser mayor a cero.")
        elif monto > self.saldo:
            print(f" Fondos insuficientes. Saldo actual: ${self.saldo:.2f}")
        else:
            self.saldo -= monto
            print(f" Retiro exitoso: ${monto:.2f}")

    # Método 4: Consulto el saldo actual
    def consultar_saldo(self):
        return self.saldo

# ------------------- PROGRAMA PRINCIPAL -------------------
if __name__ == "__main__":
    # Creo los dos objetos 
    cuenta1 = CuentaBancaria("Cristina Sarmiento", "2030277", 500.00)
    cuenta2 = CuentaBancaria("Juan Pérez", "2343466")  # Saldo por defecto: 0

    # Operaciones con la primera cuenta
    print(" CUENTA DE CRISTINA")
    cuenta1.mostrar_informacion()
    cuenta1.depositar(300.50)
    cuenta1.retirar(150)
    print(f"Saldo final: ${cuenta1.consultar_saldo():.2f}\n")

    # Operaciones con la segunda cuenta
    print(" CUENTA DE JUAN")
    cuenta2.mostrar_informacion()
    cuenta2.depositar(1200.75)
    cuenta2.retirar(400)
    cuenta2.retirar(900)  # Intento retirar más de lo que tiene
    print(f"Saldo final: ${cuenta2.consultar_saldo():.2f}\n")