from flask import Blueprint, render_template

bp = Blueprint('challenge', __name__)

@bp.route('/self-guided-challenge')
def index():
    return render_template('challenge.html')