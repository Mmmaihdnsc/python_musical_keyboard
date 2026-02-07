import keyboard
import winsound
notes = {'q': 261, 'w': 293, 'e': 329, 'r': 349, 't': 392, 'y': 440, 'u': 493,'i': 523, 'o': 587,'p': 659 }
print("Press keys q, w, e, r, t, y, u, i, o, p to play notes. Press 'esc' to exit.")
while True:
    key=keyboard.read_key()
    if key in notes:
        winsound.Beep(notes[key], 250)
    elif key==('esc'):
        break