# MotionBridge

Our team turned arm motion and muscle activity into inputs for four rehabilitation games.

**Game excerpt + sensor replay** · Python · Synthetic signals

[Project gallery](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/#project-motionbridge) · [Project brief (PDF)](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/files/motionbridge.pdf)

<img src="preview.jpg" width="640" alt="Tracked and amplified reach">

NYU Tandon · ROB-GY 6103 Mechatronics · Team 5 · Spring 2026

Anudamodaran Kumarakurup worked on integrating the ESP32 sensor stream, Jetson Orin Nano and game software. A webcam tracked arm motion. Wearable sensors supplied two separate game signals, muscle effort and steadiness.

## Try the example

Run `python3 motionbridge.py` with Python 3.9 or newer. The example uses the standard library and synthetic data. It needs no camera, electronics or recordings.

Three simulated muscle pulses arrive at 0.50, 1.00 and 8.50 seconds. The first and last clear the balloons. The second falls inside the eight-second cooldown, but the console still shows the change in steadiness.

## How the data moves

Each ESP32 packet has 13 comma-separated fields. A 12-bit MyoWare reading comes first, followed by three acceleration and three angular velocity components for the wrist, then the same six values for the elbow. The prototype sampled at 100 Hz and sent the data over UART at 115200 baud.

The game checks for a burst and displays both muscle activity and arm steadiness. A 20-sample acceleration window covers 0.2 seconds. In the final design, camera measurements fed the joint estimator independently of the wearable sensors.

## Source and scope

The four lines inside `update_game` come from the team's MotionBridge final presentation, “ESP32 Sensing Stack.” The packet order, sampling rate, threshold of 500, cooldown and window length also come from that presentation. The Python replay, console game and steadiness normalization are new illustrations of the design. The full game, original firmware and pose estimator are outside this sample.
