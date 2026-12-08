from setuptools import find_packages, setup

setup(
    name="pyramid-user-order-api",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "alembic>=1.13",
        "marshmallow>=3.20",
        "plaster_pastedeploy",
        "pyramid>=2.0",
        "pyramid_tm",
        "python-dotenv>=1.0",
        "SQLAlchemy>=2.0",
        "waitress",
        "zope.sqlalchemy",
    ],
    extras_require={"test": ["pytest>=8.0", "webtest>=3.0"]},
    entry_points={
        "paste.app_factory": ["main = pyramid_user_order:main"],
    },
)
