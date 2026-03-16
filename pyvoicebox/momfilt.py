
from ._bridge import call_matlab_function

def momfilt(*args, nout=1, **kwargs):
    return call_matlab_function('momfilt', *args, nout=nout, **kwargs)
