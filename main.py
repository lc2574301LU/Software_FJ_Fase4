
from entidades import Cliente
from servicios import ReservaSala, AlquilerEquipo, Consultoria
from reservas import Reserva

from excepciones import (
    ClienteInvalidoError,
    ReservaInvalidaError,
    registrar_evento,
    registrar_error,
    registrar_excepcion
)


print("====================================")
print("       SISTEMA SOFTWARE FJ")
print("====================================")

# PRUEBA 1: Registrar un cliente correctamente
try:
    cliente1 = Cliente(
        "Luisa Fernanda",
        "123456789",
        "luisa@gmail.com",
        "3001234567"
    )

    print("\nCLIENTE REGISTRADO:")
    print(cliente1.mostrar_informacion())
    registrar_evento("Cliente registrado correctamente.")

except ValueError as error:
    print("Error al registrar cliente:", error)
    registrar_excepcion("Error en el registro del cliente.")

else:
    print("Registro del cliente finalizado correctamente.")

finally:
    print("Proceso de registro terminado.")


# PRUEBA 2: Crear los servicios
sala = ReservaSala(
    "Sala de reuniones",
    "Sala equipada para reuniones empresariales",
    50000,
    10
)

equipo = AlquilerEquipo(
    "Computador portátil",
    "Equipo para actividades empresariales",
    30000,
    2
)

consultoria = Consultoria(
    "Asesoría tecnológica",
    "Orientación en soluciones tecnológicas",
    80000,
    "Tecnología"
)

print("\nSERVICIOS CREADOS CORRECTAMENTE.")
registrar_evento("Se crearon los tres servicios.")


# PRUEBA 3: Crear una reserva
try:
    reserva1 = Reserva(cliente1, sala, 2)

    print(reserva1.mostrar_reserva())
    registrar_evento("Reserva creada correctamente.")

except ValueError as error:
    print("Error al crear la reserva:", error)
    registrar_error("No fue posible crear la reserva.")


# PRUEBA 4: Confirmar la reserva
try:
    print("\nCONFIRMACIÓN:")
    print(reserva1.confirmar())
    registrar_evento("Reserva confirmada.")

except ValueError as error:
    print("Error:", error)
    registrar_excepcion("Error al confirmar la reserva.")


# PRUEBA 5: Intentar confirmar nuevamente
try:
    reserva1.confirmar()

except ValueError as error:
    print("\nERROR CONTROLADO:")
    print(error)
    registrar_excepcion("Intento de confirmar una reserva ya confirmada.")


# PRUEBA 6: Intentar registrar un cliente inválido
try:
    cliente2 = Cliente(
        "Carlos",
        "ABC123",
        "carlos@gmail.com",
        "3001234567"
    )

except ValueError as error:
    print("\nCLIENTE INVÁLIDO:")
    print(error)

    try:
        raise ClienteInvalidoError(
            "No se pudo registrar el cliente por datos incorrectos."
        ) from error

    except ClienteInvalidoError as error_personalizado:
        print("Excepción personalizada:", error_personalizado)
        registrar_excepcion("Registro rechazado por datos inválidos.")


# PRUEBA 7: Intentar crear una reserva con duración incorrecta
try:
    reserva2 = Reserva(cliente1, equipo, 0)

except ValueError as error:
    print("\nRESERVA INVÁLIDA:")
    print(error)
    registrar_error("Intento de crear una reserva con duración cero.")


# PRUEBA 8: Cancelar la reserva
try:
    print("\nCANCELACIÓN:")
    print(reserva1.cancelar())
    registrar_evento("Reserva cancelada correctamente.")

except ValueError as error:
    print("Error al cancelar:", error)
    registrar_excepcion("No fue posible cancelar la reserva.")


# PRUEBA 9: Crear y confirmar una reserva de equipos
try:
    reserva3 = Reserva(cliente1, equipo, 3)
    print("\nRESERVA DE EQUIPOS:")
    print(reserva3.mostrar_reserva())
    print(reserva3.confirmar())
    registrar_evento("Reserva de equipos confirmada.")

except (ValueError, NameError) as error:
    print("Error en reserva de equipos:", error)
    registrar_excepcion("Error en reserva de equipos.")


# PRUEBA 10: Crear y confirmar una reserva de consultoría
try:
    reserva4 = Reserva(cliente1, consultoria, 2)
    print("\nRESERVA DE CONSULTORÍA:")
    print(reserva4.mostrar_reserva())
    print(reserva4.confirmar())
    registrar_evento("Reserva de consultoría confirmada.")

except (ValueError, NameError) as error:
    print("Error en reserva de consultoría:", error)
    registrar_excepcion("Error en reserva de consultoría.")


# PRUEBA 11: Intentar calcular un costo con duración incorrecta
try:
    sala.calcular_costo(0)

except ValueError as error:
    print("\nERROR EN EL CÁLCULO:")
    print(error)
    registrar_error("Se intentó calcular un servicio con duración cero.")


# PRUEBA 12: Intentar cancelar nuevamente una reserva cancelada
try:
    reserva1.cancelar()

except ValueError as error:
    print("\nERROR EN LA CANCELACIÓN:")
    print(error)
    registrar_excepcion("Se intentó cancelar una reserva ya cancelada.")

print("\n====================================")
print("FIN DE LAS PRUEBAS DEL SISTEMA")
print("====================================")

print("\n===== PRUEBA DE IMPUESTOS Y DESCUENTOS =====")

print("Sala con impuesto del 19%:")
print(sala.calcular_costo(2, impuesto=19))

print("Equipo con descuento del 10%:")
print(equipo.calcular_costo(2, descuento=10))

print("Consultoría con impuesto del 19% y descuento del 5%:")
print(consultoria.calcular_costo(2, impuesto=19, descuento=5))
from excepciones import ServicioNoDisponibleError

# Prueba de servicio no disponible
consultoria.disponible = False

try:
    reserva5 = Reserva(cliente1, consultoria, 2)

except ServicioNoDisponibleError as error:
    print("\nSERVICIO NO DISPONIBLE:")
    print(error)
    registrar_error("Intento de reservar un servicio no disponible.")

finally:
    print("Finalizó la prueba de disponibilidad.")
    