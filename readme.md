# 🛸 Drone Swarm networking Simulator

A Python console-based simulation of a drone swarm with movement, messaging, and battery management.

## Features
- Random drone movement on a 2D grid
- Communication via mesh networking
- Step-by-step message relaying with emojis
- Battery depletion and drone failure simulation
- Animated console visualization

## Requirements
- Python 3.8+
- No external packages needed

## Run
```bash
python drone_mesh_sim.py
```

## Output Preview
```
⏱️  Time Step: 0042
┌────────────────────────────────────────┐
│        🛩️          ···        🛩️       │
│    ··············📡··············      │
│        🛩️      ···········      🛩️     │
└────────────────────────────────────────┘

⚙️  DRONE STATUS:
 A: ✅ | Battery= 97.8% | Pos=(12,  7)
 B: ✅ | Battery= 96.5% | Pos=(18,  5)
 C: 💀 | Battery=  0.0% | Pos=(22,  8)

🛰️  NETWORK STATUS:
 📡 Message relayed: A ➜ B

 ```
