from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


from app.models.user import User
from app.models.subscription import Subscription
from app.models.trip import Trip
from app.models.advance import Advance
from app.models.fueling import Fueling
from app.models.expense import Expense
from app.models.attachment import Attachment