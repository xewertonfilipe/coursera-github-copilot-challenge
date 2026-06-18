"""
Test cases for Todo application routes.
Tests the HTTP endpoints and application functionality.
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path to import app module
sys.path.insert(0, str(Path(__file__).parent.parent))

from app import create_app
from app.models.todo_model import db, Todo


@pytest.fixture
def app():
    """Create and configure a new app instance for each test."""
    app = create_app('TestingConfig')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Test client for the app."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Test CLI runner for the app."""
    return app.test_cli_runner()


class TestTodoRoutes:
    """Test cases for todo routes."""
    
    def test_home_route_empty(self, client):
        """Test home route returns 200 with empty todo list."""
        response = client.get('/')
        assert response.status_code == 200
        assert b'To Do App' in response.data
    
    def test_home_route_with_todos(self, client):
        """Test home route displays todos."""
        # Add a todo via the database
        with client:
            # Create a todo
            new_todo = Todo(title='Test Todo', complete=False)
            db.session.add(new_todo)
            db.session.commit()
            
            # Request home page
            response = client.get('/')
            assert response.status_code == 200
            assert b'Test Todo' in response.data
            assert b'Not Complete' in response.data
    
    def test_add_todo_post(self, client):
        """Test adding a new todo via POST."""
        response = client.post('/add', data={'title': 'New Task'}, follow_redirects=True)
        
        assert response.status_code == 200
        assert b'New Task' in response.data
        
        # Verify todo was created in database
        todo = Todo.query.filter_by(title='New Task').first()
        assert todo is not None
        assert todo.complete is False
    
    def test_add_todo_redirect(self, client):
        """Test that adding a todo redirects to home."""
        response = client.post('/add', data={'title': 'Another Task'})
        
        assert response.status_code == 302
        assert '/' in response.location
    
    def test_add_todo_empty_title(self, client):
        """Test that empty titles are not added."""
        response = client.post('/add', data={'title': ''}, follow_redirects=True)
        
        assert response.status_code == 200
        todo = Todo.query.filter_by(title='').first()
        assert todo is None
    
    def test_update_todo_toggle_complete(self, client):
        """Test toggling todo complete status."""
        # Create a todo
        new_todo = Todo(title='Task to Toggle', complete=False)
        db.session.add(new_todo)
        db.session.commit()
        todo_id = new_todo.id
        
        # Toggle complete status
        response = client.get(f'/update/{todo_id}', follow_redirects=True)
        
        assert response.status_code == 200
        
        # Verify status was toggled
        updated_todo = Todo.query.get(todo_id)
        assert updated_todo.complete is True
        assert b'Complete' in response.data
    
    def test_update_todo_toggle_incomplete(self, client):
        """Test toggling todo back to incomplete."""
        # Create a completed todo
        new_todo = Todo(title='Completed Task', complete=True)
        db.session.add(new_todo)
        db.session.commit()
        todo_id = new_todo.id
        
        # Toggle back to incomplete
        response = client.get(f'/update/{todo_id}', follow_redirects=True)
        
        updated_todo = Todo.query.get(todo_id)
        assert updated_todo.complete is False
        assert b'Not Complete' in response.data
    
    def test_delete_todo(self, client):
        """Test deleting a todo."""
        # Create a todo
        new_todo = Todo(title='Task to Delete', complete=False)
        db.session.add(new_todo)
        db.session.commit()
        todo_id = new_todo.id
        
        # Delete the todo
        response = client.get(f'/delete/{todo_id}', follow_redirects=True)
        
        assert response.status_code == 200
        
        # Verify todo was deleted
        deleted_todo = Todo.query.get(todo_id)
        assert deleted_todo is None
        assert b'Task to Delete' not in response.data
    
    def test_delete_nonexistent_todo(self, client):
        """Test deleting a non-existent todo doesn't crash."""
        # Try to delete a todo that doesn't exist
        response = client.get('/delete/999', follow_redirects=True)
        
        assert response.status_code == 200
    
    def test_update_nonexistent_todo(self, client):
        """Test updating a non-existent todo doesn't crash."""
        # Try to update a todo that doesn't exist
        response = client.get('/update/999', follow_redirects=True)
        
        assert response.status_code == 200


class TestTodoModel:
    """Test cases for Todo model."""
    
    def test_todo_creation(self, app):
        """Test creating a todo model."""
        with app.app_context():
            todo = Todo(title='Test', complete=False)
            assert todo.title == 'Test'
            assert todo.complete is False
    
    def test_todo_repr(self, app):
        """Test todo string representation."""
        with app.app_context():
            todo = Todo(title='Test', complete=False)
            todo.id = 1
            assert "Todo id=1" in repr(todo)
            assert "title='Test'" in repr(todo)
