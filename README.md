# Anime Rage Meter

A fun Python project that detects physical hits using your microphone and triggers anime-style reactions (sound + face).

## Features

- Hit detection using microphone input
- Peak-based impact detection
- One reaction per 3-second window
- Anime face reaction UI
- 10 intensity levels
- Sound + visual feedback

## Tech Stack

Python  
SoundDevice (audio input)  
NumPy (signal processing)  
Pygame (sound playback)  
Tkinter (GUI)

## Installation

Clone the repository:

git clone https://github.com/yourusername/anime-rage-meter.git

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

## How It Works

1. Microphone captures audio
2. RMS amplitude is calculated
3. Peak detection finds impact spikes
4. A gate system ensures only one trigger every 3 seconds
5. Sound + anime face reaction is triggered

## Demo

Hit your laptop → anime character gets angry

## Author

Pranab Debnath