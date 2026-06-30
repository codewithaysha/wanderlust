"""
Flask Tutorial App for Students
--------------------------------
This file demonstrates a basic Flask web application.
Students can learn about routes, templates, and handling forms.
"""

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for demonstration (not for production use)
notes = []
next_id = 1

@app.route('/')
def index():
    """Home page showing a welcome message and list of notes."""
    return render_template('index.html', notes=notes)

@app.route('/add', methods=['GET', 'POST'])
def add_note():
    """Handle adding a new note via a form."""
    global next_id
    if request.method == 'POST':
        note_content = request.form.get('content')
        if note_content:
            notes.append({'id': next_id, 'content': note_content})
            next_id += 1
        return redirect(url_for('index'))
    # GET request: show the form
    return render_template('add.html')

@app.route('/edit/<int:note_id>', methods=['GET', 'POST'])
def edit_note(note_id):
    """Handle editing an existing note."""
    note = next((n for n in notes if n['id'] == note_id), None)
    if not note:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        note_content = request.form.get('content')
        if note_content:
            note['content'] = note_content
        return redirect(url_for('index'))
    
    return render_template('edit.html', note=note)

@app.route('/delete/<int:note_id>')
def delete_note(note_id):
    """Delete a note."""
    global notes
    notes = [n for n in notes if n['id'] != note_id]
    return redirect(url_for('index'))

@app.route('/clear')
def clear_notes():
    """Clear all notes."""
    global notes
    notes = []
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Run the app in debug mode for development
    app.run(debug=True)