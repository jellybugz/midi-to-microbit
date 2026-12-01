import mido

file = mido.MidiFile("midi/rude.mid")

decimal = False
notes = []
for i, v in enumerate(file.tracks[0]):
        if type(v) == mido.Message and v.type == "note_off":
            if v.time != 0:  
                print((v.time / file.ticks_per_beat))