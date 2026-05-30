from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate  # 1. Import Migrate

db = SQLAlchemy()
migrate = Migrate()                # 2. Instantiate Migrate


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key-here'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'

    db.init_app(app)
    migrate.init_app(app, db)     # 3. Initialize with app and db

    from app.routes import main
    app.register_blueprint(main)

    return app
