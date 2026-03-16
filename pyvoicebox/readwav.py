
from ._bridge import call_matlab_function

def readwav(*args, nout=1, **kwargs):
    return call_matlab_function('readwav', *args, nout=nout, **kwargs)
