from flask import Blueprint, request, jsonify
from services.matchService import MatchService
from flasgger import swag_from

match_bp = Blueprint('matches', __name__)

@match_bp.route('/register', methods=['POST'])
@swag_from({
    'tags': ['Matches'],
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'schema': {
            'type': 'object',
            'properties': {
                's_date': {'type': 'string', 'example': '2026-03-13 10:00:00'},
                'e_date': {'type': 'string', 'example': '2026-03-13 10:30:00'},
                'winner': {'type': 'string'},
                'loser': {'type': 'string'}
            },
            'required': ['s_date', 'e_date', 'winner', 'loser']
        }
    }],
    'responses': {201: {'description': 'Partida registrada'}}
})
def register_match():
    data = request.get_json()
    try:
        match = MatchService.register_manual_match(data)
        return jsonify(match.to_dict()), 201
    except ValueError as e:
        return jsonify({'msj': str(e)}), 400
    except Exception as e:
        return jsonify({'msj': 'Error al registrar partida', 'error': str(e)}), 500