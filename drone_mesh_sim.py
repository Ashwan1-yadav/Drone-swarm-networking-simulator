import math, os, time, random, sys

COMM_RANGE = 12.0
WIDTH, HEIGHT = 40, 15
BATTERY_DECAY = 0.25
SLEEP_TIME = 0.15
DRONE_COUNT = 6

class Drone:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.battery = 100.0
        self.alive = True

    def move_random(self):
        if not self.alive:
            return
        dx, dy = random.choice([-1, 0, 1]), random.choice([-1, 0, 1])
        self.x = max(0, min(WIDTH - 1, self.x + dx))
        self.y = max(0, min(HEIGHT - 1, self.y + dy))
        self.battery -= BATTERY_DECAY
        if self.battery <= 0:
            self.alive = False
            self.battery = 0

    def pos(self):
        return (self.x, self.y)

class Network:
    def __init__(self, drones):
        self.drones = drones
        self.msg = None
        self.last_log = ""

    def distance(self, a, b):
        return math.hypot(a.x - b.x, a.y - b.y)

    def find_neighbors(self, drone):
        return [other for other in self.drones if other != drone and other.alive and self.distance(drone, other) < COMM_RANGE]

    def route(self, src, dst):
        visited = set()
        queue = [(src, [src])]
        while queue:
            node, path = queue.pop(0)
            if node == dst:
                return path
            for nb in self.find_neighbors(node):
                if nb not in visited:
                    visited.add(nb)
                    queue.append((nb, path + [nb]))
        return None

    def send_message(self, src, dst, text="DATA"):
        path = self.route(src, dst)
        if not path:
            self.msg = ("❌", None, 0, [])
            self.last_log = f"❌ No route found from {src.name} to {dst.name}"
            return False
        self.msg = (src, dst, 0, path)
        path_names = " ➜ ".join([d.name for d in path])
        self.last_log = f"💬 '{text}' started: {src.name} ➜ {dst.name} via {path_names}"
        return True

    def update_message(self):
        if not self.msg or self.msg[0] == "❌":
            return
        src, dst, progress, path = self.msg
        if progress < len(path) - 1:
            sender, receiver = path[progress], path[progress + 1]
            self.animate_transfer(sender, receiver)
            self.msg = (src, dst, progress + 1, path)
            self.last_log = f"📡 Message relayed: {sender.name} ➜ {receiver.name}"
        else:
            self.last_log = f"✅ Message reached {dst.name} successfully!"
            self.msg = None

    def animate_transfer(self, sender, receiver):
        symbols = ["📡", "📶", "💫", "⚡", "✨"]
        for sym in symbols:
            sys.stdout.write(f"\r🔁 Transmitting from {sender.name} ➜ {receiver.name} {sym}   ")
            sys.stdout.flush()
            time.sleep(0.1)
        print("\r" + " " * 50, end="\r")

def draw_scene(drones, net, t):
    os.system("cls" if os.name == "nt" else "clear")
    grid = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]
    if net.msg and net.msg[0] != "❌":
        _, _, progress, path = net.msg
        if progress < len(path) - 1:
            a, b = path[progress], path[progress + 1]
            ax, ay = a.pos()
            bx, by = b.pos()
            dx, dy = bx - ax, by - ay
            steps = int(max(abs(dx), abs(dy)))
            for i in range(steps):
                x = int(ax + (dx / steps) * i)
                y = int(ay + (dy / steps) * i)
                if 0 <= x < WIDTH and 0 <= y < HEIGHT:
                    grid[int(y)][int(x)] = random.choice([".", "·", "•"])
            grid[int(by)][int(bx)] = "📡"
    for d in drones:
        x, y = int(d.x), int(d.y)
        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            grid[y][x] = "🛩️" if d.alive else "💀"
    print(f"⏱️  Time Step: {t:04d}  (Press Ctrl+C to stop)")
    print("┌" + "─" * WIDTH + "┐")
    for row in grid:
        print("│" + "".join(row) + "│")
    print("└" + "─" * WIDTH + "┘")
    print("\n⚙️  DRONE STATUS:")
    for d in drones:
        status = "✅" if d.alive else "❌"
        print(f" {d.name}: {status} | Battery={d.battery:5.1f}% | Pos=({d.x:2d},{d.y:2d})")
    print("\n🛰️  NETWORK STATUS:")
    print(" " + net.last_log)

def simulate_swarm():
    drones = [Drone(chr(65 + i), random.randint(2, WIDTH - 3), random.randint(2, HEIGHT - 3)) for i in range(DRONE_COUNT)]
    network = Network(drones)
    print("🚀 Drone Swarm Simulation Started! (Press Ctrl+C to stop)\n")
    time.sleep(1)
    t = 0
    try:
        while True:
            for d in drones:
                d.move_random()
            if not network.msg or random.random() < 0.05:
                alive = [d for d in drones if d.alive]
                if len(alive) >= 2:
                    s, d = random.sample(alive, 2)
                    msg_type = random.choice(["Mission Data", "Telemetry", "Ping", "Map Update"])
                    network.send_message(s, d, msg_type)
            if network.msg and random.random() < 0.5:
                network.update_message()
            if t % 100 == 0 and t > 0:
                alive = [dr for dr in drones if dr.alive]
                if len(alive) > 3 and random.random() < 0.4:
                    dead = random.choice(alive[1:-1])
                    dead.alive = False
                    network.last_log = f"⚠️ Drone {dead.name} failed mid-flight!"
            draw_scene(drones, network, t)
            time.sleep(SLEEP_TIME)
            t += 1
    except KeyboardInterrupt:
        print("\n🛑 Simulation stopped by user. Goodbye!\n")

if __name__ == "__main__":
    simulate_swarm()
