
from functools import wraps

from flask import (
    Blueprint,
    current_app,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash

auth = Blueprint("auth", __name__)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("authenticated"):
            return redirect(url_for("auth.login"))

        return view(*args, **kwargs)

    return wrapped


@auth.route("/", methods=["GET", "POST"])
@auth.route("/login", methods=["GET", "POST"])
def login():

    if session.get("authenticated"):
        return redirect(url_for("main.terminal"))

    error = None

    if request.method == "POST":

        password = request.form.get("password", "")

        password_hash = current_app.config[
            "ADMIN_PASSWORD_HASH"
        ]

        if check_password_hash(password_hash, password):
            session.clear()
            session["authenticated"] = True
            session.permanent = True

            return redirect(url_for("main.terminal"))

        error = "Invalid credentials."

    return render_template("login.html", error=error)


@auth.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    return redirect(url_for("auth.login"))
