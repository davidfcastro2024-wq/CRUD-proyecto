# ─────────────────────────────────────────
#  CREATE – Crear registros
#  Operaciones que AGREGAN datos nuevos al sistema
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

    def to_dict(self):
        return {
            "usuario": self.usuario,
            "tipo": self.tipo,
            "descripcion": self.descripcion,
            "ubicacion": self.ubicacion,
            "fecha": self.fecha.strftime("%Y-%m-%d %H:%M:%S"),
            "estado": self.estado
        }


class Ciudadano:
    def __init__(self, nombre: str, correo: str):
        self._nombre = nombre
        self._correo = correo

    @property
    def nombre(self):
        return self._nombre

    # CREATE: el ciudadano crea un nuevo reporte
    def crear_reporte(self, tipo: str, descripcion: str, ubicacion: str):
        return Reporte(
            usuario=self.nombre,
            tipo=tipo,
            descripcion=descripcion,
            ubicacion=ubicacion
        )


class SistemaReportes:
    def __init__(self, archivo="reportes.json", archivo_usuarios="usuarios.json"):
        self._archivo = archivo
        self._archivo_usuarios = archivo_usuarios
        self._reportes = []
        self._usuarios = {"Ciudadanos": [], "Administradores": []}

    # CREATE: agrega un reporte a la lista y lo guarda en el JSON
    def agregar_reporte(self, reporte: Reporte):
        self._reportes.append(reporte)
        self._guardar_reportes()

    # CREATE: registra un nuevo usuario si no existe
    def agregar_usuario(self, rol: str, usuario: str, password: str) -> bool:
        for u in self._usuarios[rol]:
            if u["usuario"] == usuario:
                return False  # ya existe, no se crea duplicado
        self._usuarios[rol].append({"usuario": usuario, "password": password})
        self._guardar_usuarios()
        return True

    def _guardar_reportes(self):
        with open(self._archivo, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in self._reportes], f, indent=4, ensure_ascii=False)

    def _guardar_usuarios(self):
        with open(self._archivo_usuarios, "w", encoding="utf-8") as f:
            json.dump(self._usuarios, f, indent=4, ensure_ascii=False)


# ── Ejemplo de uso ──────────────────────
if __name__ == "__main__":
    sistema = SistemaReportes()

    # Crear usuario
    sistema.agregar_usuario("Ciudadanos", "david", "1234")

    # Crear reporte
    ciudadano = Ciudadano("david", "david@email.com")
    reporte = ciudadano.crear_reporte(
        tipo="Huecos en vía",
        descripcion="Hueco grande en la calle 5",
        ubicacion="Calle 5 con Carrera 3"
    )
    sistema.agregar_reporte(reporte)
    print("Reporte creado:", reporte.to_dict())
