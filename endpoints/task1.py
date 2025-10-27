from flask import Blueprint, render_template
import os

bp = Blueprint('task1', __name__)

@bp.route('/task1')
def index():
    return render_template('task1_beginner_homepage_template.html')