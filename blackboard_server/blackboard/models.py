import uuid
import json
from . import db  # Import db instance from __init__.py to ensure a single context


class Task(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    action = db.Column(db.String, nullable=False)
    robots = db.Column(db.String, nullable=False)
    location = db.Column(db.String, nullable=False)  # Store as JSON string
    timestamp = db.Column(db.String, nullable=False)
    created_by = db.Column(db.String, nullable=False)
    lineage = db.Column(db.String, nullable=True)
    permissions = db.Column(db.String, nullable=False)
    expiry = db.Column(db.String, nullable=False)

    def __init__(self, **kwargs):
        # Convert lists and dictionaries to JSON strings for database storage
        kwargs['robots'] = json.dumps(kwargs.get('robots', []))
        kwargs['lineage'] = json.dumps(kwargs.get('lineage', []))
        kwargs['permissions'] = json.dumps(kwargs.get('permissions', {}))
        kwargs['location'] = json.dumps(kwargs.get('location', {}))  # Ensure location is JSON-encoded
        super().__init__(**kwargs)

    def to_dict(self):
        # Safely decode JSON strings, with error handling for unexpected formats
        try:
            location = json.loads(self.location)
        except json.JSONDecodeError:
            location = {"x": 0, "y": 0}  # Default to prevent errors; adjust as needed

        try:
            robots = json.loads(self.robots)
        except json.JSONDecodeError:
            robots = []

        try:
            lineage = json.loads(self.lineage) if self.lineage else []
        except json.JSONDecodeError:
            lineage = []

        try:
            permissions = json.loads(self.permissions)
        except json.JSONDecodeError:
            permissions = {}

        return {
            'id': self.id,
            'action': self.action,
            'robots': robots,
            'location': location,
            'timestamp': self.timestamp,
            'created_by': self.created_by,
            'lineage': lineage,
            'permissions': permissions,
            'expiry': self.expiry
        }
