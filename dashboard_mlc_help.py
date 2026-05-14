import serial
import serial.tools.list_ports
import tkinter as tk
from datetime import datetime

BAUDRATE = 115200

COLORS = {
    "parado":   ("#00AA44", "🟢 PARADO"),
    "circular": ("#0066CC", "🔵 CIRCULAR"),
    "agitar":   ("#FFD700", "🔴 AGITANDO"),
    "help":   ("#CC2222", "🔴 HELP!"),
}

def find_serial_port():
    ports = list(serial.tools.list_ports.comports())

    if not ports:
        raise RuntimeError("Nenhuma porta serial encontrada.")

    print("Portas encontradas:")

    for i, p in enumerate(ports):
        print(f"{i}: {p.device} - {p.description}")

    idx = int(input("Escolha o índice da porta: "))

    return ports[idx].device

class MLCDashboard:
    def __init__(self, root, serial_port):
        self.root = root
        self.ser = serial.Serial(serial_port, BAUDRATE, timeout=0.1)

        self.counts = {
            "parado": 0,
            "circular": 0,
            "agitar": 0,
	    "help": 0,
        }

        root.title("Dashboard MLC - LSM6DSV16X")
        root.geometry("1000x600")
        root.configure(bg="black")

        self.title = tk.Label(
            root,
            text="MLC - Reconhecimento de Movimento",
            font=("Arial", 30, "bold"),
            fg="white",
            bg="black"
        )
        self.title.pack(pady=30)

        self.state_label = tk.Label(
            root,
            text="AGUARDANDO...",
            font=("Arial", 80, "bold"),
            fg="white",
            bg="black"
        )
        self.state_label.pack(expand=True)

        self.info_label = tk.Label(
            root,
            text="Aguardando dados da UART...",
            font=("Arial", 20),
            fg="white",
            bg="black"
        )
        self.info_label.pack(pady=20)

        self.counter_label = tk.Label(
            root,
            text="Parado: 0 | Circular: 0 | Agitar: 0 | Help: 0",
            font=("Arial", 20),
            fg="white",
            bg="black"
        )
        self.counter_label.pack(pady=20)

        self.read_serial()

    def update_display(self, state):
        state = state.strip().lower()

        if state not in COLORS:
            return

        color, text = COLORS[state]
        self.counts[state] += 1

        self.root.configure(bg=color)
        self.title.configure(bg=color)
        self.state_label.configure(bg=color, text=text)
        self.info_label.configure(
            bg=color,
            text=f"Última leitura: {datetime.now().strftime('%H:%M:%S')}"
        )
        self.counter_label.configure(
            bg=color,
            text=(
                f"Parado: {self.counts['parado']} | "
                f"Circular: {self.counts['circular']} | "
                f"Agitar: {self.counts['agitar']} | "
		f"Help: {self.counts['help']}"
            )
        )

    def read_serial(self):
        try:
            line = self.ser.readline().decode(errors="ignore").strip()

            if line.startswith("MLC:"):
                state = line.replace("MLC:", "")
                self.update_display(state)

        except Exception as e:
            self.info_label.configure(text=f"Erro serial: {e}")

        self.root.after(50, self.read_serial)

if __name__ == "__main__":
    port = find_serial_port()
    print(f"Usando porta: {port}")

    root = tk.Tk()
    app = MLCDashboard(root, port)
    root.mainloop()