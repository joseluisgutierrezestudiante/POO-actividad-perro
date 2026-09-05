# POO - Actividad Perro

Práctica de **Programación Orientada a Objetos (POO)** en **Python 3** mediante una
jerarquía de clases a partir de la clase base `Perro`.

Se demuestran los cuatro pilares de la POO:

| Pilar | Dónde se aplica |
|-------|-----------------|
| **Abstracción** | Modelamos solo los datos y acciones relevantes de un perro. |
| **Encapsulación** | Los atributos son privados (`_`) y se accede mediante propiedades `@property`. |
| **Herencia** | `PerroGuia`, `PerroPolicia` y `PerroCaza` heredan de `Perro`. |
| **Polimorfismo** | `ladrar()` y `correr()` se sobrescriben y se resuelven según la clase real. |

## Estructura del proyecto

```
POO-actividad-perro/
├── main.py            # Punto de entrada (demo de herencia y polimorfismo)
├── perro.py           # Clase base Perro
├── perro_guia.py      # Subclase PerroGuia
├── perro_policia.py   # Subclase PerroPolicia
├── perro_caza.py      # Subclase PerroCaza
└── README.md          # Este archivo
```

## Cómo ejecutarlo

Desde la raíz del proyecto:

```bash
python main.py
```

Salida de ejemplo:

```
=== Polimorfismo: misma variable, distintos ladridos ===
Toby ladra:   ¡Guau, guau!
Lassie ladra: ¡Guau! (alerta breve de guía)
Rex ladra:    ¡Guau, guau!
Hunter ladra: ¡Guau, guau!
```

## Diagrama de clases (UML)

```
                  +-------------------+
                  |       Perro        |
                  +-------------------+
                  | - nombre: str       |
                  | - raza: str         |
                  | - edad: int         |
                  | - color: str        |
                  +-------------------+
                  | + ladrar()         |
                  | + comer()          |
                  | + correr()         |
                  | + dormir()         |
                  +-------------------+
                        ^        ^        ^
                        |        |        |
      +-----------------+   +----+----+   +------------------+
      |                 |   |         |   |                  |
+-----+----------+  +---+--------+  +----+---------+
|   PerroGuia    |  | PerroPolicia|  |  PerroCaza   |
+----------------+  +-------------+  +--------------+
| - entrenado    |  | - unidad    |  | - presa_     |
|   : bool       |  |   : str     |  |   especialidad|
+----------------+  +-------------+  +--------------+
| + ladrar()     |  | + correr()  |  | + correr()   |
| + guiar()      |  | + rastrear()|  | + cobrar_    |
+----------------+  | + proteger()|  |   pieza()    |
                    +-------------+  +--------------+
```

## Conceptos clave

### Herencia
`PerroGuia`, `PerroPolicia` y `PerroCaza` usan `class X(Perro)` y llaman
`super().__init__(...)` para reutilizar los atributos de la clase base.

### Sobrescritura (override)
`ladrar()` y `correr()` se vuelven a definir en las subclases para dar un
comportamiento distinto al heredado.

### Polimorfismo
En `main.py` la función `mostrar_ladrido(perro: Perro)` recibe cualquier perro
y cada uno usa su propio `ladrar()`.