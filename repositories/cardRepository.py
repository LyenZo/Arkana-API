from models.Card import Card
from extentions import db

class CardRepository:
    @staticmethod
    def create(name, card_type, description, power):
        card = Card(
            name=name, 
            type=card_type, 
            description=description, 
            power=power
        )
        db.session.add(card)
        db.session.commit()
        return card

    @staticmethod
    def find_by_name(name):
        """Busca una carta específica por su nombre"""
        return Card.query.filter_by(name=name).first()
    
    @staticmethod
    def find_all_by_type(card_type):
        """Devuelve una lista de todas las cartas de un tipo (ej. Mago, Guerrero)"""
        return Card.query.filter_by(type=card_type).all()

    @staticmethod
    def get_all():
        """Obtiene todas las cartas registradas"""
        return Card.query.all()