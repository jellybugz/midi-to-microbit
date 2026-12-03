import mido

file = mido.MidiFile("midi/vania.mid", clip = True)
print(file)