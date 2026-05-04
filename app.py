import os
from flask import Flask, render_template, session, redirect

from routes.auth import auth_bp
from routes.competition import competition_bp
from routes.discussion import discussion_bp
from routes.submission import submission_bp
from routes.dashboard import dashboard_bp
from routes.profile import profile_bp
from routes.join import join_bp
from routes.admin import admin_bp

from extensions import mail

app = Flask(__name__)

# ❗ SECRET KEY (nên dùng env)
app.secret_key = os.environ.get("SECRET_KEY", "dev_key")

# =====================
# UPLOAD CONFIG
# =====================
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# =====================
# MAIL CONFIG
# =====================
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = os.environ.get("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.environ.get("MAIL_PASSWORD")

mail.init_app(app)

# =====================
# REGISTER BLUEPRINT
# =====================
app.register_blueprint(auth_bp)
app.register_blueprint(competition_bp)
app.register_blueprint(discussion_bp)
app.register_blueprint(submission_bp, url_prefix="/submission")
app.register_blueprint(dashboard_bp)
app.register_blueprint(profile_bp)
app.register_blueprint(join_bp)
app.register_blueprint(admin_bp)

# =====================
# HOME
# =====================
@app.route("/")
def home():
    if session.get("user"):
        if session.get("role") == "admin":
            return redirect("/admin-dashboard")
        return redirect("/dashboard")
    return render_template("home.html")

# =====================
# RUN APP
# =====================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)