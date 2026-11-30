from dataclasses import dataclass


@dataclass
class Issue:
    level: str      # error | warning
    code: str
    where: str
    message: str

    def __str__(self):
        return f"[{self.level.upper():7}] {self.code:22} {self.where}: {self.message}"
