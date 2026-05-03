"""Contrôleur simple pour un mini robot WALL-E.

Ce fichier ne contrôle pas de vrai moteur : il simule les commandes.
Tu peux ensuite remplacer les print() par du code GPIO, ROS2 ou Arduino.
"""

from dataclasses import dataclass


@dataclass
class RobotState:
    x: float = 0.0
    y: float = 0.0
    angle: float = 0.0
    is_moving: bool = False


class WalleController:
    def __init__(self) -> None:
        self.state = RobotState()

    def forward(self) -> str:
        self.state.y += 1
        self.state.is_moving = True
        return "WALL-E avance"

    def backward(self) -> str:
        self.state.y -= 1
        self.state.is_moving = True
        return "WALL-E recule"

    def turn_left(self) -> str:
        self.state.angle -= 15
        self.state.is_moving = True
        return "WALL-E tourne à gauche"

    def turn_right(self) -> str:
        self.state.angle += 15
        self.state.is_moving = True
        return "WALL-E tourne à droite"

    def stop(self) -> str:
        self.state.is_moving = False
        return "WALL-E s'arrête"

    def status(self) -> dict:
        return {
            "x": self.state.x,
            "y": self.state.y,
            "angle": self.state.angle,
            "is_moving": self.state.is_moving,
        }
