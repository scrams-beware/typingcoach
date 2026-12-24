# === Stage 53: Профили пользователей ===
# Project: TypingCoach
import json
import os
import time
import uuid
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional


@dataclass
class UserProfile:
    """User profile for the TypingCoach application."""
    user_id: str
    name: str
    created_at: float = field(default_factory=time.time)
    active: bool = False
    stats: Dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> Dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict) -> "UserProfile":
        return cls(**data)


class ProfileStore:
    """Manages user profiles, persistence, and active profile switching."""

    def __init__(self, storage_path: str = "profiles.json"):
        self.storage_path = storage_path
        self.profiles: Dict[str, UserProfile] = {}
        self._load()

    def _load(self) -> None:
        if os.path.exists(self.storage_path):
            with open(self.storage_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                for entry in data.get("profiles", []):
                    self.profiles[entry["user_id"]] = UserProfile.from_dict(entry)

    def save(self) -> None:
        data = {
            "profiles": [p.to_dict() for p in self.profiles.values()],
            "active_id": self.active_profile_id,
        }
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def create_profile(self, name: str) -> UserProfile:
        profile = UserProfile(user_id=str(uuid.uuid4()), name=name)
        self.profiles[profile.user_id] = profile
        self.set_active(profile.user_id)
        self.save()
        return profile

    def get_profile(self, user_id: str) -> Optional[UserProfile]:
        profile = self.profiles.get(user_id)
        if profile and not profile.active:
            profile.active = True
            self.active_profile_id = user_id
            self.save()
        return profile

    def set_active(self, user_id: str) -> None:
        if user_id in self.profiles:
            for profile in self.profiles.values():
                profile.active = (profile.user_id == user_id)
            self.active_profile_id = user_id
            self.save()

    @property
    def active_profile(self) -> Optional[UserProfile]:
        return self.get_profile(self.active_profile_id)

    @property
    def active_profile_id(self) -> Optional[str]:
        return self._active_profile_id

    @active_profile_id.setter
    def active_profile_id(self, value: Optional[str]) -> None:
        self._active_profile_id = value


if __name__ == "__main__":
    store = ProfileStore()
    p1 = store.create_profile("Anna")
    p2 = store.create_profile("Bob")
    store.set_active(p1.user_id)
    print(store.active_profile.name)
    print([p.name for p in store.profiles.values()])
