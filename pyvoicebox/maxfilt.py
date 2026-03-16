
from ._bridge import call_matlab_function

def maxfilt(*args, nout=1, **kwargs):
    return call_matlab_function('maxfilt', *args, nout=nout, **kwargs)
