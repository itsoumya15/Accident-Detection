from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Accident(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(50))

    vehicle_number = db.Column(db.String(50))
    vehicle_type = db.Column(db.String(50))

    latitude = db.Column(db.String(50))
    longitude = db.Column(db.String(50))
    address = db.Column(db.String(100))

    severity = db.Column(db.String(20))
    accident_type = db.Column(db.String(50))

    image_path = db.Column(db.String(100))
    confidence = db.Column(db.Float)

    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())