
from ._bridge import call_matlab_function

def ewgrpdel(*args, nout=1, **kwargs):
    return call_matlab_function('ewgrpdel', *args, nout=nout, **kwargs)
