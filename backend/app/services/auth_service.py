from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password
from app.schemas.user import UserRegister


class AuthService:

    @staticmethod
    def register(db: Session, user: UserRegister):

        existing = UserRepository.get_by_email(
            db,
            user.email
        )

        if existing:

            raise Exception("Email already exists")

        new_user = User(

            full_name=user.full_name,

            email=user.email,

            password=hash_password(user.password)

        )

        return UserRepository.create(
            db,
            new_user
        )