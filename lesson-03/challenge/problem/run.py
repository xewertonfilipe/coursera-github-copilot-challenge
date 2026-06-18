"""
Entry point for the Todo application.
Initializes and runs the Flask app with the factory pattern.
"""

from app import create_app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
