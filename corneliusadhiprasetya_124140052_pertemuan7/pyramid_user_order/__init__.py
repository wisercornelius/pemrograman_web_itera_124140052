import os

from dotenv import load_dotenv
from pyramid.config import Configurator
from sqlalchemy import engine_from_config
from sqlalchemy.orm import scoped_session, sessionmaker
from zope.sqlalchemy import register


def main(global_config, **settings):
    load_dotenv()
    settings["sqlalchemy.url"] = os.getenv(
        "DATABASE_URL", settings.get("sqlalchemy.url", "sqlite:///./app.db")
    )
    engine = engine_from_config(settings, "sqlalchemy.")
    dbsession = scoped_session(sessionmaker(bind=engine))
    register(dbsession)

    with Configurator(settings=settings) as config:
        config.include("pyramid_tm")
        config.add_request_method(lambda request: dbsession, "dbsession", reify=True)
        config.include(".routes")
    return config.make_wsgi_app()
