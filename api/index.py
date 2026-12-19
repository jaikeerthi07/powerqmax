import os
import sys

# Ensure InventoryManagementBE is on sys.path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BE_DIR = os.path.join(ROOT_DIR, 'InventoryManagementBE')
if BE_DIR not in sys.path:
    sys.path.insert(0, BE_DIR)

os.environ.setdefault('USE_SQLITE', 'true')

from app import create_app, db
from app.models.login import login

app = create_app()

with app.app_context():
    db.create_all()
    if not login.query.filter_by(email='admin@powerqmax.com').first():
        admin = login(
            email='admin@powerqmax.com',
            username='Admin',
            password='admin123'
        )
        db.session.add(admin)
        db.session.commit()
