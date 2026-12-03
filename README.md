a python script that converts simple midi files into a single python script you can easily flash to a v2 micro:bit

this tool works best converting monophonic midi channels, using simple enough rhythms (crotchet, quaver, semiquaver etc)

this tool does not work with any tuplet rhythms !!! (its being worked on i swear)

polyphonic tracks technically get processed with no problem, but expect it to not sound perfect. i suggest editing any midi files you convert in a daw or https://onlinesequencer.net/ to ensure it contains only the notes you want to play

how to use it:
1. put the midi files you want to convert into the "midi" folder
2. run main.py (ensure you have requirements installed)
3. select which track from each midi file you want to convert
4. then flash output.py to your micro:bit

made with love by jellybugz
p.s this project was an excuse to actually learn git, so ignore my awful commit messages. i also like barely know what im doing with it still. oh well.