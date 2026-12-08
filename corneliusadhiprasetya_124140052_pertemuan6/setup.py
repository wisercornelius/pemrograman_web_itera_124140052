from setuptools import find_packages, setup

requires = [
    "plaster_pastedeploy",
    "pyramid",
    "pyramid_jinja2",
    "pyramid_tm",
    "SQLAlchemy>=2.0",
    "alembic",
    "psycopg2-binary",
    "waitress",
    "zope.sqlalchemy",
]

setup(
    name="pyramid-mahasiswa",
    version="0.1",
    packages=find_packages(),
    install_requires=requires,
    entry_points={
        "paste.app_factory": ["main = pyramid_mahasiswa:main"],
        "console_scripts": ["initialize_db = pyramid_mahasiswa.scripts.initialize_db:main"],
    },
)
