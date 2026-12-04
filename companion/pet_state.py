"""Pure state for the pet; no desktop or file access."""

from dataclasses import dataclass


@dataclass
class PetState:
    majin: bool = False
    flying: bool = False
    paused: bool = False
    elapsed: float = 0.0
    snack_elapsed: float | None = None
    SNACK_DURATION = 1.45

    def tick(self, seconds: float) -> None:
        if self.paused:
            return
        self.elapsed += max(0.0, seconds)
        if self.snack_elapsed is not None:
            self.snack_elapsed += max(0.0, seconds)
            if self.snack_elapsed >= self.SNACK_DURATION:
                self.snack_elapsed = None

    def snack(self) -> None:
        self.snack_elapsed = 0.0

    def toggle_form(self) -> None:
        self.majin = not self.majin

    def toggle_flight(self) -> None:
        self.flying = not self.flying

    def toggle_pause(self) -> None:
        self.paused = not self.paused
