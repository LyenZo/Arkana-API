# Corrección: Asegúrate de que el nombre del archivo en la carpeta sea CardRepository.py
# En Linux, 'cardRepository' (minúscula) y 'CardRepository' (mayúscula) son diferentes.
from repositories.cardRepository import CardRepository

class CardService:
    @staticmethod
    def register_card(data):
        # 1. Validación de existencia
        # Usamos el repositorio para buscar por nombre
        existing_card = CardRepository.find_by_name(data['name'])
        if existing_card:
            raise ValueError(f"La carta '{data['name']}' ya esta registrada.")

        # 2. Validación de reglas de negocio
        if data.get('power') is None or int(data['power']) < 0:
            raise ValueError("El poder de la carta no puede ser negativo o estar vacío.")

        # 3. Mapeo y creación
        # Importante: 'card_type' es como lo espera el método 'create' del repositorio
        return CardRepository.create(
            name=data['name'],
            card_type=data['type'],
            description=data['description'],
            power=data['power']
        )

    @staticmethod
    def get_all_cards():
        """Obtener el catálogo completo de cartas"""
        return CardRepository.get_all()

    @staticmethod
    def get_cards_by_type(card_type):
        """Filtrar cartas por su categoría (ej. Mago, Guerrero)"""
        return CardRepository.find_all_by_type(card_type)