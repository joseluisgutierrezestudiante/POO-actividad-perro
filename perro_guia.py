"""
Clase PerroGuia: hereda de Perro.

Añade el atributo `entrenado` y el comportamiento `guiar()`.
Sobrescribe `ladrar()` con un ladrido más breve (perros guía ya entrenados
no ladran fuerte para no confundir a la persona a la que guían).
"""

from perro import Perro


class PerroGuia(Perro):
    def __init__(self, nombre: str, raza: str, edad: int, color: str,
                 entrenado: bool) -> None:
        super().__init__(nombre, raza, edad, color)
        self.entrenado = entrenado

    @property
    def entrenado(self) -> bool:
        """Indica si el perro completó el entrenamiento de guía."""
        return self._entrenado

    @entrenado.setter
    def entrenado(self, valor: bool) -> None:
        self._entrenado = bool(valor)

    def ladrar(self) -> str:
        """Ladrido breve, propio de un perro guía entrenado."""
        return "¡Guau! (alerta breve de guía)"

    def guiar(self) -> str:
        """Guía a una persona por una ruta segura."""
        if not self.entrenado:
            return f"{self.nombre} aún no está entrenado para guiar."
        return f"{self.nombre} guía a su dueño por una ruta segura."