import mido
import os
import sys


notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
def noteNumIntoPitchName(num):
    return notes[num % 12] + str(num // 12 - 1)

def searchChannels(pTracks):
    tracks = []
    for i, track in enumerate(pTracks):
        name = None
        channel = None
        noteCount = 0
        for msg in track:
            if msg.type == "track_name":
                name = msg.name
            elif msg.type == "program_change":
                channel = msg.channel
            elif msg.type == "note_on" and msg.velocity > 0:
                noteCount += 1
        tracks.append((i, name, channel, noteCount))
    return tracks

templateSong = {
        "name":"",
        "tempo":0,
        "notes": [],
        "ticks": 0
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


    tempo = 500000  
    for track in file.tracks:
        for v in track:
            if v.is_meta and v.type == "set_tempo":
                tempo = v.tempo
                break
        else:
            continue
        break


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
print("then flash output.py to your microbit and enjoy :)")

input("\npress enter to begin. ")


total = len(os.listdir("midi"))
for idx, file in enumerate(os.listdir("midi")):
    sys.stdout.write("\033[2J\033[H") 
    tracks = searchChannels(mido.MidiFile("midi/" + file, clip = True).tracks)

    for i, name, ch, count in tracks:
        if count == 0:
            continue  # skip tempo/meta-only tracks
        tag = " (drums)" if ch == 9 else ""
        print(f"track {i}: {name}  [midi ch {ch}, {count} notes]{tag}")
    print("\n-----------------------------\n")

    choice = input(f'input which track to use for file "{file}". ({idx + 1}/{total}): ')
    convert(file, int(choice))
    
with open("template", "r")as f:
        template = f.read()

        output = template.replace("#here", str(processedSongs))

        with open("output.py", "w") as f:
            f.write(output)
            print("output.py written successfully")
