from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base


#1. Create the engine
engine = create_engine('postgresql://rolanveroncruz:1lap2ace@localhost:5432/stembysteps')


#2. Create the Base registry that all models will inherit from
Base = declarative_base()