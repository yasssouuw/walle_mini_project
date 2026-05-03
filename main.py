"""Simulation console du mini robot WALL-E."""

from robot_controller import WalleController


def main() -> None:
    robot = WalleController()

    print("Mini WALL-E Robot - Simulation")
    print("Commandes : z=avancer, s=reculer, q=gauche, d=droite, x=stop, exit=quitter")

    while True:
        command = input("Commande > ").strip().lower()

        if command == "z":
            message = robot.forward()
        elif command == "s":
            message = robot.backward()
        elif command == "q":
            message = robot.turn_left()
        elif command == "d":
            message = robot.turn_right()
        elif command == "x":
            message = robot.stop()
        elif command == "exit":
            print("Fin de la simulation.")
            break
        else:
            message = "Commande inconnue"

        print(message)
        print("État :", robot.status())


if __name__ == "__main__":
    main()
