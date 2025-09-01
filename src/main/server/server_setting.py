from flask import Flask

from src.models.redis.settings.connection import RedisConnectionHandler
from src.models.sqlite.settings.connection import SQLiteConnectionHandle

redis_connection_handler = RedisConnectionHandler()
sqlite_connection_handle = SQLiteConnectionHandle()

redis_connection_handler.connect()
sqlite_connection_handle.connect()

app = Flask(__name__)

from src.main.routes.products_routes import products_routes_bp

app.register_blueprint(products_routes_bp)