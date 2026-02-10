from flask import Flask
from flask_restful import Api
from flask_migrate import Migrate

from db import db
from resources.routes import routes


def create_app(config_name="DevelopmentConfig"):
    app = Flask(__name__)
    app.config.from_object(f"config.{config_name}")

    db.init_app(app)
    api = Api(app)
    migrate = Migrate(app, db)

    [api.add_resource(*route) for route in routes]

    @app.teardown_appcontext
    def commit_on_teardown(exc=None):
        if exc is None:
            db.session.commit()
        db.session.remove()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)