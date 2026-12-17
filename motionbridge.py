"""MotionBridge | NYU Tandon, ROB-GY 6103, Spring 2026, Team 5.

The body of update_game is transcribed from the team's final presentation.
Everything else is a standalone portfolio example using synthetic measurements.
"""

from collections import deque
from math import hypot, isfinite
from statistics import pstdev

SAMPLES_PER_SECOND = 100
EMG_THRESHOLD = 500
COOLDOWN = 8 * SAMPLES_PER_SECOND
WINDOW = 20


def update_game(arduino, game, hud, emg_status):
    """Original game-loop excerpt, final presentation, ESP32 Sensing Stack."""
    if arduino.check_burst():
        game.emg_burst()
    steady = arduino.get_steadiness()
    hud.draw(steady, emg_status)


class Replay:
    """Decode the project's 13-field sensor packet in a fixed-rate simulation."""

    def __init__(self):
        self.wrist = deque(maxlen=WINDOW)
        self.elbow = deque(maxlen=WINDOW)
        self.emg = 0
        self.sample = -1
        self.ready_at = 0

    def feed(self, line):
        fields = list(map(float, line.strip().split(",")))
        if len(fields) != 13 or not all(map(isfinite, fields)):
            raise ValueError("Expected 13 finite CSV values")
        if not fields[0].is_integer() or not 0 <= fields[0] <= 4095:
            raise ValueError("Expected a 12-bit EMG reading")
        self.sample += 1
        self.emg = int(fields[0])
        # The six gyroscope values are present but unused in this example.
        self.wrist.append(hypot(*fields[1:4]))
        self.elbow.append(hypot(*fields[7:10]))

    def check_burst(self):
        if self.sample < self.ready_at or self.emg < EMG_THRESHOLD:
            return False
        self.ready_at = self.sample + COOLDOWN
        return True

    def get_steadiness(self):
        # Illustrative normalization for synthetic acceleration in g.
        if len(self.wrist) < WINDOW:
            return None
        spread = (pstdev(self.wrist) + pstdev(self.elbow)) / 2
        return 1 / (1 + spread)


class BalloonDemo:
    def __init__(self):
        self.bursts = []

    def emg_burst(self):
        self.bursts.append(self.time)
        print(f"{self.time:.2f} s | clear balloons")

    def draw(self, steady, emg_status):
        if steady is not None and emg_status:
            print(f"  Steadiness {steady:.3f} | EMG above threshold")


def main():
    sensor, demo = Replay(), BalloonDemo()
    for k in range(901):
        # Three synthetic muscle pulses at 0.50, 1.00 and 8.50 seconds.
        # The second pulse falls within the eight-second cooldown.
        emg = 680 if k in (50, 100, 850) else 140
        z = 1 + 0.2 * (-1) ** k if 80 <= k <= 100 else 1
        sensor.feed(f"{emg},0,0,{z},0,0,0,0,0,1,0,0,0")
        demo.time = k / SAMPLES_PER_SECOND
        update_game(sensor, demo, demo, sensor.emg >= EMG_THRESHOLD)
    assert demo.bursts == [0.5, 8.5]


if __name__ == "__main__":
    main()
