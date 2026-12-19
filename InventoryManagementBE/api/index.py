import os
import sys

# Ensure parent directory (InventoryManagementBE) is on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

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
