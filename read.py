# ─────────────────────────────────────────
#  READ – Leer registros
#  Operaciones que CONSULTAN datos del sistema
# ─────────────────────────────────────────

import json
from datetime import datetime


class Reporte:
    def __init__(self, usuario, tipo, descripcion, ubicacion, estado="Pendiente"):
        self.usuario = usuario
        self.tipo = tipo
        self.descripcion = descripcion
        self.ubicacion = ubicacion
        self.fecha = datetime.now()
        self.estado = estado

    # READ: reconstruye un objeto Reporte desde un diccionario (leído del JSON)
    @staticmethod
    def from_dict(data: dict):
        r = Reporte(
            usuario=data["usuario"],
            tipo=data["tipo"],
            descripcion=data["descripcion"],
            ubicacion=data["ubicacion"],
            estado=data["estado"]
        )
        r.fecha = datetime.strptime(data["fecha"], "%Y-%m-%d %H:%M:%S")
        return r

    def __repr__(self):
        return f"[{self.estado}] {self.tipo} – {self.usuario} ({self.fecha.strftime('%Y-%m-%d')})"


class SistemaReportes:
    def __init__(self, archivo="reportes.json", archivo_usuarios="usuarios.json"):
        self._archivo = archivo
        self._archivo_usuarios = archivo_usuarios
        # READ: al iniciar el sistema se cargan todos los datos desde el JSON
        self._reportes = self._cargar_reportes()
        self._usuarios = self._cargar_usuarios()

    # READ: lee el archivo JSON y convierte cada entrada en un objeto Reporte
    def _cargar_reportes(self) -> list:
        try:
            with open(self._archivo, "r", encoding="utf-8") as f:
                return [Reporte.from_dict(r) for r in json.load(f)]
        except FileNotFoundError:
            return []

    # READ: lee el archivo JSON de usuarios
    def _cargar_usuarios(self) -> dict:
        try:
            with open(self._archivo_usuarios, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return {"Ciudadanos": [], "Administradores": []}

    # READ: devuelve solo los reportes del usuario indicado (vista ciudadano)
    def obtener_reportes_por_usuario(self, nombre: str) -> list:
        return [r for r in self._reportes if r.usuario == nombre]

    # READ: devuelve todos los reportes del sistema (vista administrador)
    def obtener_todos_reportes(self) -> list:
        return self._reportes

    # READ: valida credenciales de un usuario para el login
    def validar_usuario(self, rol: str, usuario: str, password: str) -> bool:
        for u in self._usuarios[rol]:
            if u["usuario"] == usuario and u["password"] == password:
                return True
        return False


# ── Ejemplo de uso ──────────────────────
if __name__ == "__main__":
    sistema = SistemaReportes()

    # Leer todos los reportes
    todos = sistema.obtener_todos_reportes()
    print(f"Total de reportes: {len(todos)}")
    for r in todos:
        print(r)

    # Leer reportes de un usuario específico
    mis_reportes = sistema.obtener_reportes_por_usuario("david")
    print(f"\nReportes de 'david': {len(mis_reportes)}")

    # Validar login
    valido = sistema.validar_usuario("Ciudadanos", "david", "1234")
    print(f"\nLogin válido: {valido}")
