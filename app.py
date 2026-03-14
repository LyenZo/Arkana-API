from flask import Flask
from config import Config 
from extentions import db, migrate, swagger, JWT 


from models.User import User
from models.Card import Card
from models.Match import Match


from controllers.HomeController import blueprint_home
from controllers.UserController import user_bp
from controllers.CardController import card_bp
from controllers.MatchController import match_bp 

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    
    db.init_app(app)
    migrate.init_app(app, db)
    swagger.init_app(app)
    JWT.init_app(app)

    # Registro de Blueprints
    app.register_blueprint(blueprint_home, url_prefix='/api/')
    app.register_blueprint(user_bp, url_prefix='/api/auth')
    app.register_blueprint(card_bp, url_prefix='/api/cards') 
    app.register_blueprint(match_bp, url_prefix='/api/matches')

    @app.route('/')
    def home():
        return {
            'msj': 'Bienvenido a la API de Arkana',
            'status': 'Online'
        }

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )