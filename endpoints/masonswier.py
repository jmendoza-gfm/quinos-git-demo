from flask import Blueprint, render_template

# TODO: Replace 'your_username' with your actual username e.g. 'jmendoza'
bp = Blueprint('masonswier', __name__)

# TODO: Replace 'your_username' with your actual username
@bp.route('/masonswier') # e.g. '/jmendoza'
def index():
    # TODO: Update template name 'task1' with your username (e.g. 'jmendoza.html')
    return render_template('task1.html')