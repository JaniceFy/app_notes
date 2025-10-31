from flask import Blueprint, redirect, request, render_template, url_for, flash, session

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # VALIDAR CREDENCIALEs
        username = request.form["username"]
        if username == "admin":
            session['user'] = username
            return redirect(url_for('notes.home'))
        else:
            flash("Nombre de usuario incorrecto", "error")
    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    flash("Has cerrado sesión exitosamente.", "success")
    return redirect(url_for('auth.login'))