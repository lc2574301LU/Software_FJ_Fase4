
import logging
import os

# Crear carpeta para guardar los registros
os.makedirs("logs", exist_ok=True)

# Configurar el archivo de registro de eventos y errores
logging.basicConfig(
    filename="logs/software_fj.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


class ErrorSoftwareFJ(Exception):
    """Excepción general del sistema Software FJ."""
    pass


class ClienteInvalidoError(ErrorSoftwareFJ):
    """Error cuando los datos del cliente no son válidos."""
    pass


class ReservaInvalidaError(ErrorSoftwareFJ):
    """Error cuando una reserva no puede procesarse."""
    pass


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    """Error cuando un servicio no está disponible."""
    pass


def registrar_evento(mensaje):
    """Registra un evento normal en el archivo de log."""
    logging.info(mensaje)


def registrar_error(mensaje):
    """Registra un error en el archivo de log."""
    logging.error(mensaje)


def registrar_excepcion(mensaje):
    """Registra una excepción con sus detalles."""
    logging.exception(mensaje)
