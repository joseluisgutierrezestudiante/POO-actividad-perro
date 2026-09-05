"""
Clase base: representa a un perro genérico.

Atributos (encapsulados con @property):
    nombre: str
    raza: str
    edad: int
    color: str

Comportamientos comunes:
    ladrar(), comer(), correr(), dormir()
"""


class Perro:
    def __init__(self, nombre: str, raza: str, edad: int, color: str) -> None:
        self._nombre = ""
        self._raza = ""
        self._edad = 0
        self._color = ""
        self.nombre = nombre
        self.raza = raza
        self.edad = edad
        self.color = color

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del perro."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def raza(self) -> str:
        """Devuelve la raza del perro."""
        return self._raza

    @raza.setter
    def raza(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La raza no puede estar vacía.")
        self._raza = valor.strip()

    @property
    def edad(self) -> int:
        """Devuelve la edad del perro en años."""
        return self._edad

    @edad.setter
    def edad(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("La edad no puede ser negativa.")
        self._edad = valor

    @property
    def color(self) -> str:
        """Devuelve el color del perro."""
        return self._color

    @color.setter
    def color(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El color no puede estar vacío.")
        self._color = valor.strip()

    def ladrar(self) -> str:
        """Hace ladrar al perro."""
        return "¡Guau, guau!"

    def comer(self) -> str:
        """Hace comer al perro."""
        return f"{self.nombre} está comiendo su alimento."

    def correr(self) -> str:
        """Hace correr al perro."""
        return f"{self.nombre} corre a velocidad normal."

    def dormir(self) -> str:
        """Hace dormir al perro."""
        return f"{self.nombre} está durmiendo (zzz)."

    def __str__(self) -> str:
        return (
            f"Perro(nombre='{self.nombre}', raza='{self.raza}', "
            f"edad={self.edad}, color='{self.color}')"
        )