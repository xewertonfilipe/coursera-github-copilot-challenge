"""
Database models for the Todo application.
Defines the Todo model and SQLAlchemy instance.
"""

from flask_sqlalchemy import SQLAlchemy

# SQLAlchemy instance - shared across the application
db = SQLAlchemy()


class Todo(db.Model):
    """Todo model representing a task item."""
    
    __tablename__ = 'todo'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    complete = db.Column(db.Boolean, default=False)
    
    def __repr__(self):
        return f"<Todo id={self.id} title='{self.title}' complete={self.complete}>"
