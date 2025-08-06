from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Session

from app.core.security import verify_password
from app.models.user import User

class AuthService:
    def authenticate(self, db: Session, email: str, password: str) -> Optional[User]:
        """Authenticate a user"""
        user = db.query(User).filter(User.email == email).first()
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    def get_current_user(self, db: Session, token: str) -> Optional[User]:
        """Get current user from token"""
        from app.core.security import verify_token
        try:
            payload = verify_token(token)
            email: str = payload.get("sub")
            if email is None:
                return None
            user = db.query(User).filter(User.email == email).first()
            return user
        except Exception:
            return None

    def get_current_time(self) -> datetime:
        """Get current UTC time"""
        return datetime.utcnow()

    def update_user_last_login(self, db: Session, user: User) -> None:
        """Update user's last login time"""
        user.last_login_at = self.get_current_time()
        db.commit()

    def is_user_active(self, user: User) -> bool:
        """Check if user is active"""
        return user.is_active if user else False 