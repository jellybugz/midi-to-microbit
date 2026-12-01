import mido
import os

notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
def noteNumIntoPitchName(num):
    return notes[num % 12] + str(num // 12 - 1)

templateSong = {
        "name":"",
        "tempo":0,
        "notes": []
    }

processedSongs = []

def convert(aFile, channel):
    file = mido.MidiFile("midi/" + aFile, clip=True)

    #scale tempo
    tempoScaled = False
    lengthMult = 1
    while tempoScaled == False:

        decimal = False
        notes = []
        for i, v in enumerate(file.tracks[channel]):
                if type(v) == mido.Message and v.type == "note_off":
                    try:   
                        thingy = (v.time / file.ticks_per_beat) * lengthMult
                        if thingy != 0:
                            if not thingy.is_integer() or thingy < 1:
                                decimal = True
                    except:
                        print("ERROR!!!!!!" + str(lengthMult))
                        break
                        tempoScaled = True
                        decimal = False
                        

        if not decimal:
            tempoScaled = True
            break
        else:
            print("scaled")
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
                    song.append("r:" + str(round((v.time / file.ticks_per_beat) * lengthMult)))
                    

            if v.type == "note_off":
                if v.time > 0:
                    song.append(noteNumIntoPitchName(v.note) + ":" + str(round((v.time / file.ticks_per_beat) * lengthMult)))

    

    processed = templateSong.copy()
    processed["name"] = aFile
    processed["notes"] = song
    processed["tempo"] = round(60000000 / tempo)
    processed["ticks"] = lengthMult
    processedSongs.append(processed)



    return(song)


print("welcome to the world's best midi to microbit converter")
print('this tool converts all midi files in the "midi" folder into a single python script you can flash to your microbit')
print("after flashing it, use the A and B buttons to select the song and press the golden logo to play it")
print('helpful tip: when selecting a channel, type "skip" to skip the current file, or "list" to see the channels it has.')

total = len(os.listdir("midi"))
for i, file in enumerate(os.listdir("midi")):
    channel = input('input which channel to use for file  "' + str(file) + '". (' + str(i + 1) + "/" + str(total) + "): ")
    convert(file, int(channel))
    

print(processedSongs)

with open("template", "r")as f:
        template = f.read()

        output = template.replace("#here", str(processedSongs))

        with open("output.py", "w") as f:
            f.write(output)

