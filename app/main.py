
import shlex

from flask import (
    Blueprint,
    Flask,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from flask_wtf.csrf import CSRFProtect

from app.config import Config
from app.auth import auth, login_required
from app.inventory import load_servers, get_server


main = Blueprint("main", __name__)

csrf = CSRFProtect()


@main.route("/terminal", methods=["GET", "POST"])
@login_required
def terminal():

    servers = load_servers()
    selected = None
    ssh_command = None

    if request.method == "POST":

        selection = request.form.get("selection", "").strip()

        if selection:

            selected = get_server(selection)

            if selected is None:
                flash("Invalid server selection.")
            else:
                ssh_command = (
                    "ssh "
                    "-o StrictHostKeyChecking=yes "
                    f"{shlex.quote(selected['username'])}@"
                    f"{shlex.quote(selected['ip'])}"
                )

    return render_template(
        "terminal.html",
        servers=servers,
        selected=selected,
        ssh_command=ssh_command,
    )


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    csrf.init_app(app)

    app.register_blueprint(auth)
    app.register_blueprint(main)

    return app


app = create_app()
