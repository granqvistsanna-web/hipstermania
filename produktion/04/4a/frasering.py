"""Phrase-level direction for the four existing 4A performances."""
import numpy as np
import parselmouth
from parselmouth.praat import call

# Local frame, pitch adjustment in semitones, relative duration.
# Keep the attacks of p, t and k close to their original time. Each
# stressed vowel borrows time from the rest of the same phrase.
accents = {
    # Vi kan väl bara köpa en?
    1: [(0,0,1),(4,-.6,.95),(6,.8,1.05),(8,-.4,.95),(10,1.55,1.1),
        (13,-.65,.93),(16,-1,1),(18,1.55,1.09),(21,-.35,.93),
        (23,1.05,1),(25,-.85,1),(27,.1,1),(29,1.8,1),(31,0,1)],
    # Sextiofyra kronor, Ingrid.
    2: [(8,0,1),(12,-.75,.95),(16,.4,1),(17.5,1.25,1.13),
        (20,-.55,1),(22,1.7,.98),(25,0,.91),(29,-.65,1),
        (31,1.15,1.12),(34,-.6,.94),(37,.65,1),(40,-.9,.97),
        (43,1.65,1.1),(46,-.55,.97),(49,0,1)],
    # Du la NIOhundra på den där TRÖJAN i torsdags.
    3: [(1,0,1),(4,-.95,.96),(6,.55,1),(9,-.85,.94),(12,1.7,1.12),
        (15,.75,1.03),(17,-1,1),(20,1.2,1.08),(23,-.35,.94),
        (26,0,.94),(29,.85,1),(32,-.8,.97),(35,1.5,1.06),
        (38,1.8,1.11),(40,-.5,.97),(42,.65,.95),(45,-.5,1),
        (48,1.45,1.1),(51,-.45,.94),(54,.9,1),(56,0,1)],
    # Leave the laugh, pause and breath intact. A smaller lift in the aside.
    4: [(9,0,1),(11,.3,.96),(14,-1,1.05),(16,1.05,1),
        (19,-.55,.94),(22,.6,1),(25,-.7,.95),(29,.45,1.02),
        (32,1.35,1.11),(35,-.65,.98),(38,.85,.98),(41,0,1),
        (62,0,1),(65,-.45,.97),(67,1.15,1.1),(70,-.7,.97),
        (73,.15,.97),(76,-.55,1),(79,1.25,1.04),(82,-.7,.97),
        (84,.65,1.02),(88,-.25,1),(91,0,1)]
}


def phrasing(n, samples):
    """PSOLA keeps the recorded vocal tract and shifts only local prosody."""
    source = parselmouth.Sound(samples, sampling_frequency=44100)
    manip = call(source, 'To Manipulation', .005, 110, 410)
    tier = call(manip, 'Extract pitch tier')
    timing = call(manip, 'Extract duration tier')
    times, steps, lengths = np.array(accents[n]).T
    # Keep the integral equal to the original duration up to each pause.
    for a, b in ([(9, 41), (62, 91)] if n == 4 else [(times[0], times[-1])]):
        ix = (times >= a) & (times <= b)
        widths = np.diff(times[ix])
        weights = np.convolve(widths, [.5, .5])
        change = lengths[ix]-1
        change[1:-1] -= np.dot(change, weights)/sum(weights[1:-1])
        lengths[ix] = 1+change
    for f, factor in zip(times, lengths):
        if f/24 < source.duration:
            call(timing, 'Add point', f/24, factor)
    call([manip, timing], 'Replace duration tier')
    # Rebuild from the actual pitch marks to preserve unvoiced consonants.
    target = call('Create PitchTier', 'direction', 0., source.duration)
    for i in range(1, call(tier, 'Get number of points')+1):
        t = call(tier, 'Get time from index', i)
        hz = call(tier, 'Get value at index', i)
        delta = np.interp(t*24, times, steps) * (1.55 if n in (1, 3) else 1.3)
        call(target, 'Add point', t, hz * 2**(delta/12))
    call([manip, target], 'Replace pitch tier')
    y = call(manip, 'Get resynthesis (overlap-add)').values[0]
    y = np.pad(y, (0,max(0,len(samples)-len(y))))[:len(samples)]
    # Match the original recording outside the voiced passages.
    f = np.arange(len(y))*24/44100
    blend = np.interp(f, [8,10,39,41,62,64,87,91], [0,1,1,0,0,1,1,0], left=0, right=0) if n==4 else 1
    return (samples+(y-samples)*blend).astype(samples.dtype)
