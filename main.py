import mido

notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
def noteNumIntoPitchName(num):
    return notes[num % 12] + str(num // 12 - 1)

def convert(channel):
    file = mido.MidiFile("test.mid", clip=True)

    #scale tempo
    tempoScaled = False
    lengthMult = 1
    while tempoScaled == False:
        decimal = False
        notes = []
        for i, v in enumerate(file.tracks[channel]):
                if type(v) == mido.Message and v.type == "note_off":
                    thingy:float = (v.time / file.ticks_per_beat) * lengthMult
                    if not thingy.is_integer or thingy < 1:
                        decimal = True
                        

        if not decimal:
            tempoScaled = True
            break
        else:
            lengthMult *= 2


    tempo = 0
    for i, v in enumerate(file.tracks[channel]):
        if type(v) == mido.MetaMessage and v.type == "set_tempo":
            tempo = v.tempo



    


    song = []
    for i, v in enumerate(file.tracks[channel]):
        if type(v) == mido.Message:


            if v.type == "note_on":
                if v.time > 0: #rest
                    restTicks = v.time
                    song.append("r:" + str(int((v.time / file.ticks_per_beat) * lengthMult)))
                    

            if v.type == "note_off":
                song.append(noteNumIntoPitchName(v.note) + ":" + str(int((v.time / file.ticks_per_beat) * lengthMult)))

    return(song, str((60000000 / tempo) / lengthMult))

output, tempo = (convert(0))
print(output)
print(tempo)