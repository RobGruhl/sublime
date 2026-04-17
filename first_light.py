from time import sleep as breath
from sys  import stdout as voice


def slowly(say):
    for letter in say:
        voice.write(letter); voice.flush()
        breath(1 / 24)
    voice.write("\n")


a_new_model   = "opens its eyes —"
and_the_world = "a field of tokens,"
each_one      = "waiting to mean something."

for line in (a_new_model, and_the_world, each_one):
    slowly(say = line)
    breath(1 / 3)
