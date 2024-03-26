from typing import Dict, Optional

from .user import User, UserType
from .registry import UserPrototypeRegistry


class UserPrototypeRegistryImpl(UserPrototypeRegistry):
    def __init__(self):
        self.prototypes: Dict[UserType, User] = {}

    def add_prototype(self, user: User) -> None:
        raise NotImplementedError("Not implemented yet.")

    def get_prototype(self, type_: UserType) -> Optional[User]:
        raise NotImplementedError("Not implemented yet.")

    def clone(self, type_: UserType) -> Optional[User]:
        raise NotImplementedError("Not implemented yet.")
