# Notes are represented with MIDI Numbers (Integers 0-127)

tuning = [
    (6, 40),  # Low E
    (5, 45),  # A
    (4, 50),  # D
    (3, 55),  # G
    (2, 59),  # B
    (1, 64)   # High E
]

maxFret = 20

# Dictionary where inputting a midi number gives back an array of all possible string/fret combos

midiToStringFret = {
    'C' : [],
    'C#' : [],
    'D' : [],
    'D#' : [],
    'E' : [],
    'F' : [],
    'F#' : [],
    'G' : [],
    'G#' : [],
    'A' : [],
    'A#' : [],
    'B' : []
    }

for i in range(0, 121, 12):
    midiToStringFret['C'].append(i)
for i in range(1, 122, 12):
    midiToStringFret['C#'].append(i)
for i in range(2, 123, 12):
    midiToStringFret['D'].append(i)
for i in range(3, 124, 12):
    midiToStringFret['D#'].append(i)
for i in range(4, 125, 12):
    midiToStringFret['E'].append(i)
for i in range(5, 126, 12):
    midiToStringFret['F'].append(i)
for i in range(6, 127, 12):
    midiToStringFret['F#'].append(i)
for i in range(7, 128, 12):
    midiToStringFret['G'].append(i)
for i in range(8, 121, 12):
    midiToStringFret['G#'].append(i)
for i in range(9, 121, 12):
    midiToStringFret['A'].append(i)
for i in range(10, 121, 12):
    midiToStringFret['A#'].append(i)
for i in range(11, 121, 12):
    midiToStringFret['B'].append(i)

# for key in midiToStringFret:
#     print(key + ": " + str(midiToStringFret[key]))

# Program should take in note info: Midi pitch number (octaves included), start time and end time of the note being played

# Func that takes in Midi pitch and gives back all possible string/fret combos
def midiToStringFretCombo(midiPitch):
    pass

