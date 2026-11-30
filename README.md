
# SOFTWARE FJ - Sistema de Gestión de Servicios

## 1. Descripción del proyecto

Software FJ es un sistema desarrollado en Python que permite gestionar los servicios de una empresa dedicada a ofrecer reservas de salas, alquiler de equipos y consultorías especializadas.

El sistema utiliza programación orientada a objetos para organizar la información, administrar las reservas, calcular costos y controlar errores durante la ejecución.

## 2. Objetivo general

Desarrollar una aplicación modular en Python que permita gestionar clientes, servicios y reservas mediante los principios de programación orientada a objetos y el manejo avanzado de excepciones.

## 3. Servicios disponibles

- Reserva de salas de reuniones.
- Alquiler de equipos tecnológicos.
- Consultorías especializadas.

## 4. Estructura del proyecto

- `main.py`: ejecuta e integra el sistema.
- `entidades.py`: contiene la clase Cliente.
- `servicios.py`: contiene la clase abstracta Servicio y sus tres especializaciones.
- `reservas.py`: administra la creación, confirmación y cancelación de reservas.
- `excepciones.py`: contiene las excepciones personalizadas y el registro de eventos y errores.
- `logs/`: almacena los registros de ejecución.

## 5. Conceptos de programación orientada a objetos

El proyecto aplica:

- Abstracción mediante la clase Servicio.
- Herencia mediante las clases especializadas.
- Polimorfismo mediante los métodos de cálculo de costos.
- Encapsulamiento mediante atributos privados y propiedades.

## 6. Manejo de excepciones

El sistema utiliza estructuras try, except, else y finally, además de excepciones personalizadas y encadenamiento de excepciones.

Los eventos y errores se almacenan en el archivo `logs/software_fj.log`.

## 7. Requisitos para ejecutar el proyecto

- Python 3 instalado.
- Visual Studio Code o un editor compatible.
- Sistema operativo Windows, Linux o macOS.

## 8. Ejecución

Abrir la terminal en la carpeta del proyecto y ejecutar:

```bash
python main.py
```

## 9. Autora

Luisa Fernanda Carmona.

Proyecto académico desarrollado para el curso Programación de la Universidad Nacional Abierta y a Distancia (UNAD).
