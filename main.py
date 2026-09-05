"""
Punto de entrada de la aplicación.

Demuestra el uso de la jerarquía de clases:
    Perro (base) -> PerroGuia, PerroPolicia, PerroCaza

Incluye ejemplos de herencia y de polimorfismo.
"""

from perro import Perro
from perro_caza import PerroCaza
from perro_guia import PerroGuia
from perro_policia import PerroPolicia


def mostrar_ladrido(perro: Perro) -> None:
    """
    Demuestra el polimorfismo: aunque el parámetro es de tipo Perro,
    se ejecuta el `ladrar()` de la clase real de cada objeto.
    """
    print(f"{perro.nombre} ladra: {perro.ladrar()}")


def main() -> None:
    perro_comun = Perro("Toby", "Mestizo", 3, "Café")
    perro_guia = PerroGuia("Lassie", "Labrador Retriever", 4, "Dorado", True)
    perro_policia = PerroPolicia("Rex", "Pastor Alemán", 5, "Negro y fuego", "K9")
    perro_caza = PerroCaza("Hunter", "Pointer", 2, "Blanco y naranja", "Faisán")

    print("=== Herencia ===")
    print(perro_comun)
    print(perro_guia)
    print(perro_policia)
    print(perro_caza)

    print()
    print("=== Métodos heredados de Perro ===")
    print(perro_guia.comer())
    print(perro_policia.dormir())
    print(perro_caza.comer())

    print()
    print("=== Comportamientos propios de cada subclase ===")
    print(perro_guia.guiar())
    print(perro_policia.rastrear())
    print(perro_policia.proteger())
    print(perro_caza.cobrar_pieza())

    print()
    print("=== Polimorfismo: misma variable, distintos ladridos ===")
    mostrar_ladrido(perro_comun)
    mostrar_ladrido(perro_guia)
    mostrar_ladrido(perro_policia)
    mostrar_ladrido(perro_caza)


if __name__ == "__main__":
    main()