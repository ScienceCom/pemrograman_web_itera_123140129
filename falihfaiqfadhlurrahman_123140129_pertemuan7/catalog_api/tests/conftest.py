import pytest
import transaction
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import webtest
import zope.sqlalchemy

from catalog_api import main
from catalog_api.models.meta import Base


@pytest.fixture(scope='session')
def dbengine():
    engine = create_engine(
        'sqlite:///:memory:',
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)


@pytest.fixture
def dbsession(dbengine):
    connection = dbengine.connect()
    trans = connection.begin()
    Session = sessionmaker(bind=connection)
    session = Session()
    zope.sqlalchemy.register(session, transaction_manager=transaction.manager)

    yield session

    session.close()
    trans.rollback()
    connection.close()


@pytest.fixture
def testapp(dbengine):
    app = main({'__file__': 'testing.ini'}, dbengine=dbengine)
    return webtest.TestApp(app)