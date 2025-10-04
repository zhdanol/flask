from sqlalchemy import Column, DateTime, Integer, String, create_engine, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
USER = os.environ.get('POSTGRES_USER', 'postgres')
PASS = os.environ.get('POSTGRES_PASSWORD', '1589')
DB_NAME = os.environ.get('POSTGRES_DB_NAME', 'advert_db')
HOST = os.environ.get('POSTGRES_HOST', 'localhost')
PORT = os.environ.get('POSTGRES_PORT', '5432')
    
engine = create_engine(f"postgresql://{USER}:{PASS}@{HOST}:{PORT}/{DB_NAME}")
Base = declarative_base()
Base.metadata.bind = engine
Session = sessionmaker(bind=engine)

class Advert(Base):
    
    __tablename__ = 'advertisements'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False, unique=True)
    description = Column(String(1000), nullable=False)
    owner = Column(String(100), nullable=False)
    create_date = Column(DateTime, server_default=func.now())
    
# Base.metadata.drop_all(engine)
# Base.metadata.create_all(engine)