import mido
import os
import sys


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

sys.stdout.write("\033[2J\033[H") 
print("welcome to the world's best midi to microbit converter")
print('\nhow to use it: ')
print('put the midi files you want to convert in the "midi" folder.')
print("you'll then choose what channel it should use from each file.")
print("then flash output.py to your microbit and enjoy")

input("\npress enter to begin. ")
sys.stdout.write("\033[2J\033[H") 

total = len(os.listdir("midi")) + 1
for i, file in enumerate(os.listdir("midi")):
    channel = input('input which channel to use for file  "' + str(file) + '". (' + str(i + 1) + "/" + str(total) + "): ")
    convert(file, int(channel))
    
with open("template", "r")as f:
        template = f.read()

        output = template.replace("#here", str(processedSongs))

        with open("output.py", "w") as f:
            f.write(output)

