from flask import Blueprint, render_template

bp = Blueprint('task0', __name__)

# TODO: Add your first name here (no brackets)
@bp.route('/your_first_name')
def index():
    return render_template('task1_beginner_homepage_template.html')