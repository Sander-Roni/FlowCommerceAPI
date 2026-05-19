from Models.EcommerceModel import db
from sqlalchemy.orm import sessionmaker

def EcommerceSession():
    Ecommerce_session  = None
    try:
        SessionEcommerce = sessionmaker(bind=db)
        Ecommerce_session = SessionEcommerce()
        yield Ecommerce_session
    finally:
        Ecommerce_session.close()