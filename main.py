import sounddevice as sd
import numpy as np
import pygame
import tkinter as tk
from PIL import Image, ImageTk
from config import *
import time
from collections import deque
import queue


# AUDIO INITIALIZATION

pygame.mixer.init()

sounds = [pygame.mixer.Sound(file) for file in LOCAL_SOUNDS]


# GUI INITIALIZATION

root = tk.Tk()
root.title("Anime Rage Meter")

label = tk.Label(root)
label.pack()

current_face = None


def update_face(path):

    global current_face

    img = Image.open(path)
    img = img.resize((300, 300))

    current_face = ImageTk.PhotoImage(img)

    label.config(image=current_face)


# AUDIO DETECTION PARAMETERS

WINDOW_SIZE = 8
window = deque(maxlen=WINDOW_SIZE)

trigger_threshold = INTENSITY_LEVELS[0]
noise_floor = 0.003

previous_volume = 0


# EVENT SYSTEM

event_queue = queue.Queue()


# GATE SYSTEM
# Only one sound every 3 sec

GATE_DURATION = 3.0
gate_locked = False


def unlock_gate():

    global gate_locked

    gate_locked = False

    print("Ready for next hit")


# INTENSITY MAPPING

def get_intensity_level(volume):

    for i, threshold in enumerate(INTENSITY_LEVELS):

        if volume < threshold:
            return i

    return len(INTENSITY_LEVELS) - 1


# AUDIO CALLBACK

def detect_hit(indata, frames, time_info, status):

    global previous_volume

    volume = np.sqrt(np.mean(indata**2))

    window.append(volume)

    smoothed = np.mean(window)

    rising = smoothed > previous_volume
    falling = smoothed < previous_volume

    # detect peak
    if falling and previous_volume > trigger_threshold and previous_volume > noise_floor:

        event_queue.put(previous_volume)

    previous_volume = smoothed


# EVENT PROCESSOR


def process_events():

    global gate_locked

    try:
        while True:

            volume = event_queue.get_nowait()

            if gate_locked:
                continue

            level = get_intensity_level(volume)

            print(f"Hit Level {level+1} | volume={volume:.4f}")

            sounds[level].play()

            update_face(FACE_LEVELS[level])

            gate_locked = True

            root.after(int(GATE_DURATION * 1000), unlock_gate)

    except queue.Empty:
        pass

    root.after(20, process_events)



# APPLICATION START


print("Listening for hits...")

update_face(FACE_LEVELS[0])

stream = sd.InputStream(callback=detect_hit, channels=1)

stream.start()

root.after(20, process_events)

root.mainloop()