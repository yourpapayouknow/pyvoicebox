
from ._bridge import call_matlab_function

def glotlf(*args, nout=1, **kwargs):
    return call_matlab_function('glotlf', *args, nout=nout, **kwargs)
