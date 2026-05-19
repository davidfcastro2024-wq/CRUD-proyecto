# ─────────────────────────────────────────
#  UPDATE – Actualizar registros
#  Operaciones que MODIFICAN datos existentes
# ─────────────────────────────────────────

import json
from datetime import datetime

ESTADOS_VALIDOS = ["Pendiente", "En revisión", "En proceso", "Resuelto", "Rechazado"]


class Reporte:
    def __init__(self, usuario, tipo, descripcion, ubicacion, estado="Pendiente"):
        self.usuario = usuario
        self.tipo = tipo
        self.descripcion = descripcion
        self.ubicacion = ubicacion
        self.fecha = datetime.now()
        self.estado = estado

    # UPDATE: modifica el estado del reporte en memoria
    def cambiar_estado(self, nuevo_estado: str):
        if nuevo_estado in ESTADOS_VALIDOS:
            self.estado = nuevo_estado
        else:
            raise ValueError(f"Estado inválido: {nuevo_estado}")

    def to_dict(self):
        return {
            "usuario": self.usuario,
            "tipo": self.tipo,
            "descripcion": self.descripcion,
            "ubicacion": self.ubicacion,
            "fecha": self.fecha.strftime("%Y-%m-%d %H:%M:%S"),
            "estado": self.estado
        }

    @staticmethod
    def from_dict(data):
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
        return f"[{self.estado}] {self.tipo} – {self.usuario}"


class SistemaReportes:
    def __init__(self, archivo="reportes.json", archivo_usuarios="usuarios.json"):
        self._archivo = archivo
        self._archivo_usuarios = archivo_usuarios
        self._reportes = self._cargar_reportes()
        self._usuarios = self._cargar_usuarios()

    def _cargar_reportes(self):
        try:
            with open(self._archivo, "r", encoding="utf-8") as f:
                return [Reporte.from_dict(r) for r in json.load(f)]
        except FileNotFoundError:
            return []

    def _cargar_usuarios(self):
        try:
            with open(self._archivo_usuarios, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return {"Ciudadanos": [], "Administradores": []}

    def _guardar_reportes(self):
        with open(self._archivo, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in self._reportes], f, indent=4, ensure_ascii=False)

    # UPDATE: busca el reporte por índice, cambia su estado y guarda en el JSON
    def cambiar_estado_reporte(self, indice: int, nuevo_estado: str) -> bool:
        if 0 <= indice < len(self._reportes):
            self._reportes[indice].cambiar_estado(nuevo_estado)
            self._guardar_reportes()  # persiste el cambio en el archivo
            return True
        return False  # índice fuera de rango

    def obtener_todos_reportes(self):
        return self._reportes


# ── Ejemplo de uso ──────────────────────
if __name__ == "__main__":
    sistema = SistemaReportes()

    reportes = sistema.obtener_todos_reportes()
    if reportes:
        print("Antes:", reportes[0])
        # Cambiar el estado del primer reporte
        sistema.cambiar_estado_reporte(0, "En revisión")
        print("Después:", reportes[0])
    else:
        print("No hay reportes para actualizar.")
