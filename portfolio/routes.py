from flask import Blueprint, render_template, request, redirect, url_for, flash
from forms import ContactForm
from models import db, ContactMessage, PortfolioView, Skill, Project
from sqlalchemy.exc import SQLAlchemyError


main_bp = Blueprint("main", __name__)


@main_bp.before_request
def track_view():
    if request.path == "/":
        ip_address = request.headers.get("X-Forwarded-For", request.remote_addr)
        view = PortfolioView(page="home", ip_address=ip_address, user_agent=request.headers.get("User-Agent"))
        try:
            db.session.add(view)
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()


@main_bp.route("/")
def index():
    form = ContactForm()
    skills = Skill.query.order_by(Skill.id).all()
    projects = Project.query.order_by(Project.id).all()
    return render_template("index.html", form=form, skills=skills, projects=projects)


@main_bp.route("/contact", methods=["POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        contact_message = ContactMessage(
            name=form.name.data.strip(),
            email=form.email.data.strip(),
            phone=form.phone.data.strip() or None,
            subject=form.subject.data.strip() or None,
            message=form.message.data.strip(),
        )
        try:
            db.session.add(contact_message)
            db.session.commit()
            flash("Your message has been received. I will get back to you soon.", "success")
        except SQLAlchemyError:
            db.session.rollback()
            flash("The message could not be saved right now. Please email me directly.", "error")
        return redirect(url_for("main.index", _anchor="contact"))

    for field, errors in form.errors.items():
        for error in errors:
            flash(f"{field.title()}: {error}", "error")
    return redirect(url_for("main.index", _anchor="contact"))


@main_bp.route("/health")
def health():
    return {"status": "ok"}
