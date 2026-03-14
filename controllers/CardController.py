from flask import Blueprint, request, jsonify
from services.cardService import CardService # Asegúrate de que coincida con el nombre del archivo
from flasgger import swag_from

card_bp = Blueprint('cards', __name__)

@card_bp.route('/register', methods=['POST'])
@swag_from({
    'tags': ['Cards'],
    'summary': 'Registrar una nueva carta en el sistema',
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'name': {'type': 'string', 'description': 'Nombre de la carta'},
                'type': {'type': 'string', 'description': 'Tipo (ej. Guerrero, Mago)'},
                'description': {'type': 'string', 'description': 'Habilidad o lore'},
                'power': {'type': 'integer', 'description': 'Puntos de poder'}
            },
            'required': ['name', 'type', 'description', 'power']
        }
    }],
    'responses': {
        201: {'description': 'Carta creada exitosamente'},
        400: {'description': 'Error en los datos enviados'}
    }
})
def register_card():
    data = request.get_json()
    try:
        # CORRECCIÓN: Llamamos a register_card pasando el diccionario completo 'data'
        # Esto coincide con la lógica de negocio que valida duplicados y poder negativo
        new_card = CardService.register_card(data)
        
        return jsonify(new_card.to_dict()), 201
    except ValueError as e:
        # Captura errores específicos de validación (ej. poder negativo o nombre duplicado)
        return jsonify({'msj': str(e)}), 400
    except Exception as e:
        # Captura errores inesperados de base de datos o sintaxis
        return jsonify({'msj': 'Error interno al registrar la carta', 'error': str(e)}), 500