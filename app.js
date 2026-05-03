function sendCommand(command) {
  const messages = {
    forward: "WALL-E avance ⬆️",
    backward: "WALL-E recule ⬇️",
    left: "WALL-E tourne à gauche ⬅️",
    right: "WALL-E tourne à droite ➡️",
    stop: "WALL-E s'arrête 🛑"
  };

  document.getElementById("status").textContent = messages[command] || "Commande inconnue";
}
