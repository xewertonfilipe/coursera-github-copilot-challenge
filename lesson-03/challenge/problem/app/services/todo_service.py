"""
Business logic for Todo operations.
Encapsulates all database operations for todos.
"""

from app.models.todo_model import db, Todo


def get_all_todos():
    """
    Retrieve all todos from database.
    
    Returns:
        list: List of all Todo objects.
    """
    return Todo.query.all()


def add_todo(title):
    """
    Create and save a new todo to database.
    
    Args:
        title (str): The title of the new todo.
        
    Returns:
        Todo: The newly created Todo object.
    """
    new_todo = Todo(title=title, complete=False)
    db.session.add(new_todo)
    db.session.commit()
    print(f'New todo: {new_todo}')
    return new_todo


def toggle_todo_complete(todo_id):
    """
    Toggle the complete status of a todo.
    
    Args:
        todo_id (int): The ID of the todo to toggle.
        
    Returns:
        Todo: The updated Todo object, or None if not found.
    """
    todo = Todo.query.filter_by(id=todo_id).first()
    if todo:
        todo.complete = not todo.complete
        db.session.commit()
    return todo


def delete_todo(todo_id):
    """
    Delete a todo from database.
    
    Args:
        todo_id (int): The ID of the todo to delete.
        
    Returns:
        bool: True if deleted, False if not found.
    """
    todo = Todo.query.filter_by(id=todo_id).first()
    if todo:
        db.session.delete(todo)
        db.session.commit()
        return True
    return False
