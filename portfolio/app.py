from flask import Flask, render_template
from config import Config
from models import db, migrate, mail
from routes import main_bp


def create_app(config_class=Config):
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)
    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()
        seed_default_content()

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_error(error):
        return render_template("404.html"), 500

    return app


def seed_default_content():
    from models import Project, Skill

    if Skill.query.count() == 0:
        default_skills = [
            Skill(name="HTML5", category="Frontend", proficiency=96, icon="fa-brands fa-html5", description="Semantic layouts and accessible interfaces."),
            Skill(name="CSS3", category="Frontend", proficiency=94, icon="fa-brands fa-css3-alt", description="Modern responsive styling and visual systems."),
            Skill(name="JavaScript ES6", category="Frontend", proficiency=92, icon="fa-brands fa-js", description="Interactive UI, DOM logic, and animations."),
            Skill(name="React", category="Frontend", proficiency=88, icon="fa-brands fa-react", description="Component-driven client-side experiences."),
            Skill(name="Python", category="Backend", proficiency=95, icon="fa-brands fa-python", description="Robust business logic and automation."),
            Skill(name="Flask", category="Backend", proficiency=93, icon="fa-solid fa-flask", description="Scalable APIs and clean web application architecture."),
            Skill(name="REST API", category="Backend", proficiency=90, icon="fa-solid fa-network-wired", description="Endpoint design and third-party integrations."),
            Skill(name="PostgreSQL", category="Database", proficiency=91, icon="fa-solid fa-database", description="Relational models and performant querying."),
            Skill(name="Git & GitHub", category="Tools", proficiency=94, icon="fa-brands fa-github", description="Version control and team collaboration."),
            Skill(name="VS Code", category="Tools", proficiency=95, icon="fa-solid fa-code", description="Productive development workflows and debugging."),
        ]
        db.session.add_all(default_skills)

    if Project.query.count() == 0:
        default_projects = [
            Project(
                title="Delivery Tracking System",
                description="A courier operations dashboard for shipment lifecycle monitoring, status updates, and workflow control.",
                technologies="Flask • PostgreSQL • JavaScript",
                features="Live delivery tracking, order management, truck assignment, role-based workflow",
                github_url="https://github.com",
                live_url="https://example.com",
                image="delivery.svg"
            ),
            Project(
                title="Health Insurance & Financial System",
                description="A secure portal for managing insurance policies, claims, and financial reports with clarity and trust.",
                technologies="Python • Flask • REST APIs",
                features="Claims workflow, policy dashboard, form validation, reporting views",
                github_url="https://github.com",
                live_url="https://example.com",
                image="insurance.svg"
            ),
            Project(
                title="Water Can Supply Management System",
                description="An inventory and service management platform for supply chain operations and service scheduling.",
                technologies="Flask • PostgreSQL • Bootstrap",
                features="Inventory tracking, delivery scheduling, customer requests, admin dashboard",
                github_url="https://github.com",
                live_url="https://example.com",
                image="water.svg"
            ),
            Project(
                title="Professional Portfolio Website",
                description="A premium developer portfolio with animated sections, responsive design, and polished interaction patterns.",
                technologies="HTML5 • CSS3 • JavaScript • Flask",
                features="Glassmorphism, motion design, resume viewer, contact system, SEO-ready structure",
                github_url="https://github.com",
                live_url="https://example.com",
                image="portfolio.svg"
            ),
        ]
        db.session.add_all(default_projects)

    db.session.commit()


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(__import__("os").environ.get("PORT", 5000)), debug=app.config.get("DEBUG", False))
