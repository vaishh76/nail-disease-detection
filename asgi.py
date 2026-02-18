from asgiref.wsgi import WsgiToAsgi
from app.main import app as flask_app

# Wrap the Flask WSGI app for ASGI servers (uvicorn/hypercorn)
asgi_app = WsgiToAsgi(flask_app)
