"""
Routes for Todo application.
Defines all HTTP endpoints using Flask Blueprints.
"""

from flask import Blueprint, render_template, request, redirect, url_for
from app.services.todo_service import (
    get_all_todos,
    add_todo,
    toggle_todo_complete,
    delete_todo
)

# Create blueprint for todo routes
todo_bp = Blueprint('todo', __name__)


@todo_bp.route('/')
def home():
    """
    Display all todos.
    
    Returns:
        Rendered template with list of todos.
    """
    todo_list = get_all_todos()
    return render_template('base.html', todo_list=todo_list)


@todo_bp.route('/add', methods=['POST'])
def add():
    """
    Add a new todo.
    
    Returns:
        Redirect to home page.
    """
    title = request.form.get('title')
    if title and title.strip():
        add_todo(title.strip())
    return redirect(url_for('todo.home'))


@todo_bp.route('/update/<int:todo_id>')
def update(todo_id):
    """
    Toggle the complete status of a todo.
    
    Args:
        todo_id (int): The ID of the todo to update.
        
    Returns:
        Redirect to home page.
    """
    toggle_todo_complete(todo_id)
    return redirect(url_for('todo.home'))


@todo_bp.route('/delete/<int:todo_id>')
def delete(todo_id):
    """
    Delete a todo.
    
    Args:
        todo_id (int): The ID of the todo to delete.
        
    Returns:
        Redirect to home page.
    """
    delete_todo(todo_id)
    return redirect(url_for('todo.home'))
