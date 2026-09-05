"""
Clase PerroPolicia: hereda de Perro.

Añade el atributo `unidad` (grupo policial al que pertenece) y los
comportamientos `rastrear()` y `proteger()`.
Sobrescribe `correr()` para reflejar su velocidad en persecuciones.
"""

from perro import Perro


class PerroPolicia(Perro):
    def __init__(self, nombre: str, raza: str, edad: int, color: str,
                 unidad: str) -> None:
        super().__init__(nombre, raza, edad, color)
        self._unidad = ""
        self.unidad = unidad

    @property
    def unidad(self) -> str:
        """Devuelve la unidad policial del perro."""
        return self._unidad

    @unidad.setter
    def unidad(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La unidad no puede estar vacía.")
        self._unidad = valor.strip()

    def correr(self) -> str:
        """Corre a gran velocidad en persecución."""
        return f"{self.nombre} corre a gran velocidad en persecución."

    def rastrear(self) -> str:
        """Rastrea un olor y sigue la pista."""
        return f"{self.nombre} rastrea un olor siguiendo la pista."

    def proteger(self) -> str:
        """Protege a su oficial en el operativo."""
        return f"{self.nombre} protege a su oficial en el operativo."