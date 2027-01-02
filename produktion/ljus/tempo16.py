"""Klippning och automatisk ljussättning av 001 Tempo 16."""
from skugga import HERE, PROD, render

A, B = 327, 430                          # nyckelbilder i Tempo 15 runt stycket
# Stillheten före överlämningen bort, burkbilderna kortare i början, vägen in i skålen i dubbel fart
# och klippet till Emma sex rutor tidigare.
KEEP = [327, *range(344, 362), *range(364, 373), *range(379, 390), 390, *range(392, 415, 2), *range(415, 424)]

def light(source, dest):
    return render(1, source=source, dest=dest, split=False)


if __name__ == '__main__':
    print(light(PROD/'001-TikTok-Tempo-v16-polerad.mp4', HERE/'001-Toalettkon-v16.mp4'))
