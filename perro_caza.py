"""
Clase PerroCaza: hereda de Perro.

Añade el atributo `presa_especialidad` y el comportamiento `cobrar_pieza()`.
Sobrescribe `correr()` para reflejar su resistencia en el campo.
"""

from perro import Perro


class PerroCaza(Perro):
    def __init__(self, nombre: str, raza: str, edad: int, color: str,
                 presa_especialidad: str) -> None:
        super().__init__(nombre, raza, edad, color)
        self._presa_especialidad = ""
        self.presa_especialidad = presa_especialidad

    @property
    def presa_especialidad(self) -> str:
        """Devuelve la presa a la que está entrenado."""
        return self._presa_especialidad

    @presa_especialidad.setter
    def presa_especialidad(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La presa de especialidad no puede estar vacía.")
        self._presa_especialidad = valor.strip()

    def correr(self) -> str:
        """Corre con gran resistencia por el campo."""
        return f"{self.nombre} corre con gran resistencia por el campo."

    def cobrar_pieza(self) -> str:
        """Cobra la pieza cazada y la devuelve al cazador."""
        return (
            f"{self.nombre} cobra la pieza de {self.presa_especialidad} "
            "y la devuelve."
        )