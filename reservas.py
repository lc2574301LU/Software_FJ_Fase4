
from datetime import datetime
from entidades import Cliente
from servicios import Servicio
from excepciones import ReservaInvalidaError


class Reserva:
    """Representa una reserva realizada en Software FJ."""

    contador = 0

    def __init__(self, cliente, servicio, duracion):

        if not isinstance(cliente, Cliente):
            raise TypeError("La reserva debe tener un cliente válido.")

        if not isinstance(servicio, Servicio):
            raise TypeError("La reserva debe tener un servicio válido.")

        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
         raise ReservaInvalidaError(
            "La duración de la reserva debe ser mayor que cero."
            )

        servicio.validar_disponibilidad()

        Reserva.contador += 1

        self.__codigo = Reserva.contador
        self.__cliente = cliente
        self.__servicio = servicio
        self.__duracion = duracion
        self.__estado = "Pendiente"
        self.__fecha = datetime.now()

    @property
    def codigo(self):
        return self.__codigo

    @property
    def estado(self):
        return self.__estado

    @property
    def cliente(self):
        return self.__cliente

    @property
    def servicio(self):
        return self.__servicio

    def calcular_total(self):
        return self.__servicio.calcular_costo(self.__duracion)

    def confirmar(self):
        if self.__estado != "Pendiente":
            raise ValueError("Solo se pueden confirmar reservas pendientes.")

        self.__estado = "Confirmada"
        return "Reserva confirmada correctamente."

    def cancelar(self):
        if self.__estado == "Cancelada":
            raise ValueError("La reserva ya está cancelada.")

        self.__estado = "Cancelada"
        return "Reserva cancelada correctamente."

    def procesar(self):
        if self.__estado != "Pendiente":
            raise ValueError("La reserva no está pendiente.")

        return self.confirmar()

    def mostrar_reserva(self):
        return (
            f"\n===== INFORMACIÓN DE LA RESERVA =====\n"
            f"Código: {self.__codigo}\n"
            f"Cliente: {self.__cliente.nombre}\n"
            f"Servicio: {self.__servicio.nombre}\n"
            f"Duración: {self.__duracion}\n"
            f"Costo total: ${self.calcular_total():,.0f}\n"
            f"Estado: {self.__estado}\n"
            f"Fecha: {self.__fecha.strftime('%d/%m/%Y %H:%M')}"
        )
