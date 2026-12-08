from pyramid.config import Configurator
from pyramid.request import Request
from sqlalchemy import engine_from_config
from sqlalchemy.orm import scoped_session, sessionmaker
from zope.sqlalchemy import register

from .models import Base


def main(global_config, **settings):
    engine = engine_from_config(settings, "sqlalchemy.")
    dbsession_factory = sessionmaker()
    dbsession_factory.configure(bind=engine)
    dbsession = scoped_session(dbsession_factory)
    register(dbsession)

    def get_dbsession(request: Request):
        return dbsession

    with Configurator(settings=settings) as config:
        config.include("pyramid_tm")
        config.add_request_method(get_dbsession, "dbsession", reify=True)
        config.include(".routes")
        config.scan(".views")
    return config.make_wsgi_app()
