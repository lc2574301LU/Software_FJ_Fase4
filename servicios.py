
from abc import ABC, abstractmethod
from excepciones import ServicioNoDisponibleError


class Servicio(ABC):
    """Clase abstracta de los servicios de Software FJ."""

    def __init__(self, nombre, descripcion):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del servicio es obligatorio.")

        if not isinstance(descripcion, str) or not descripcion.strip():
            raise ValueError("La descripción es obligatoria.")

        self.nombre = nombre
        self.descripcion = descripcion
        self.disponible = True

    def validar_disponibilidad(self):
        if not self.disponible:
            raise ServicioNoDisponibleError(
                f"El servicio {self.nombre} no está disponible."
            )

    def validar_calculo(self, duracion, impuesto, descuento):
        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ValueError("La duración debe ser mayor que cero.")

        if not isinstance(impuesto, (int, float)) or isinstance(impuesto, bool) or not 0 <= impuesto <= 100:
            raise ValueError("El impuesto debe estar entre 0 y 100.")

        if not isinstance(descuento, (int, float)) or isinstance(descuento, bool) or not 0 <= descuento <= 100:
            raise ValueError("El descuento debe estar entre 0 y 100.")

    def aplicar_impuesto_descuento(self, costo, impuesto, descuento):
        return costo + (costo * impuesto / 100) - (costo * descuento / 100)

    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def mostrar_detalle(self):
        pass

class ReservaSala(Servicio):

    def __init__(self, nombre, descripcion, costo_hora, capacidad):
        super().__init__(nombre, descripcion)

        if not isinstance(costo_hora, (int, float)) or isinstance(costo_hora, bool) or costo_hora <= 0:
            raise ValueError("El costo por hora debe ser positivo.")

        if not isinstance(capacidad, int) or isinstance(capacidad, bool) or capacidad <= 0:
            raise ValueError("La capacidad debe ser un entero positivo.")

        self.costo_hora = costo_hora
        self.capacidad = capacidad

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_calculo(duracion, impuesto, descuento)
        costo = self.costo_hora * duracion
        return self.aplicar_impuesto_descuento(costo, impuesto, descuento)

    def mostrar_detalle(self):
        return (
            f"Servicio: {self.nombre}\n"
            f"Descripción: {self.descripcion}\n"
            f"Capacidad: {self.capacidad} personas"
        )


class AlquilerEquipo(Servicio):

    def __init__(self, nombre, descripcion, costo_dia, cantidad):
        super().__init__(nombre, descripcion)

        if not isinstance(costo_dia, (int, float)) or isinstance(costo_dia, bool) or costo_dia <= 0:
            raise ValueError("El costo diario debe ser positivo.")

        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero positivo.")

        self.costo_dia = costo_dia
        self.cantidad = cantidad

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_calculo(duracion, impuesto, descuento)
        costo = self.costo_dia * duracion * self.cantidad
        return self.aplicar_impuesto_descuento(costo, impuesto, descuento)

    def mostrar_detalle(self):
        return (
            f"Servicio: {self.nombre}\n"
            f"Descripción: {self.descripcion}\n"
            f"Cantidad de equipos: {self.cantidad}"
        )


class Consultoria(Servicio):

    def __init__(self, nombre, descripcion, tarifa_hora, especialidad):
        super().__init__(nombre, descripcion)

        if not isinstance(tarifa_hora, (int, float)) or isinstance(tarifa_hora, bool) or tarifa_hora <= 0:
            raise ValueError("La tarifa por hora debe ser positiva.")

        if not isinstance(especialidad, str) or not especialidad.strip():
            raise ValueError("La especialidad es obligatoria.")

        self.tarifa_hora = tarifa_hora
        self.especialidad = especialidad

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        self.validar_calculo(duracion, impuesto, descuento)
        costo = self.tarifa_hora * duracion
        return self.aplicar_impuesto_descuento(costo, impuesto, descuento)

    def mostrar_detalle(self):
        return (
            f"Servicio: {self.nombre}\n"
            f"Descripción: {self.descripcion}\n"
            f"Especialidad: {self.especialidad}"
        )

