class Cliente:
    def __init__(self, identificación: str, nombre: str, correo: str):
        self._identificación = identificación
        self._nombre = nombre
        self._correo = correo
        
    @property
    def identificación(self):
        return self._identificación
    
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def correo(self):
        return self._correo
        
    def mostrar_información(self) -> str:
        return (
            f"ID: {self.identificación} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )    
        