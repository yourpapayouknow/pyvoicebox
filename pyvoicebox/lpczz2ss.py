
from ._bridge import call_matlab_function

def lpczz2ss(*args, nout=1, **kwargs):
    return call_matlab_function('lpczz2ss', *args, nout=nout, **kwargs)
