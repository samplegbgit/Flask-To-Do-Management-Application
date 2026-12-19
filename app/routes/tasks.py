
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)


@tasks_bp.route('/')
def view_tasks():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    tasks = Task.query.filter_by(user_id=session['user_id']).all()
    return render_template('task.html', tasks=tasks)


@tasks_bp.route('/add', methods=['POST'])
def add_tasks():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    title = request.form.get('title', '').strip()

    if title:
        new_task = Task(
            title=title,
            status='Pending',
            user_id=session['user_id']
        )
        db.session.add(new_task)
        db.session.commit()
        flash('Task added successfully.', 'success')
    else:
        flash('Please enter a task.', 'danger')

    return redirect(url_for('tasks.view_tasks'))



@tasks_bp.route('/edit/<int:task_id>', methods=['POST'])
def edit_task(task_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    task = Task.query.filter_by(
        id=task_id,
        user_id=session['user_id']
    ).first_or_404()

    new_title = request.form.get('title', '').strip()

    if not new_title:
        flash('Task title cannot be empty.', 'danger')
    else:
        task.title = new_title
        db.session.commit()
        flash('Task updated successfully.', 'success')

    return redirect(url_for('tasks.view_tasks'))



@tasks_bp.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    task = Task.query.filter_by(
        id=task_id,
        user_id=session['user_id']
    ).first_or_404()

    db.session.delete(task)
    db.session.commit()

    flash('Task deleted successfully.', 'success')
    return redirect(url_for('tasks.view_tasks'))


@tasks_bp.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_status(task_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    task = Task.query.filter_by(
        id=task_id,
        user_id=session['user_id']
    ).first_or_404()

    if task.status == 'Pending':
        task.status = 'Working'
    elif task.status == 'Working':
        task.status = 'Done'
    else:
        task.status = 'Pending'

    db.session.commit()

    flash('Task status updated.', 'success')
    return redirect(url_for('tasks.view_tasks'))


@tasks_bp.route('/clear', methods=['POST'])
def clear_tasks():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    Task.query.filter_by(user_id=session['user_id']).delete()
    db.session.commit()

    flash('All your tasks have been cleared.', 'info')
    return redirect(url_for('tasks.view_tasks'))
