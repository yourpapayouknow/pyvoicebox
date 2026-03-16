
from ._bridge import call_matlab_function

def lpczz2ar(*args, nout=1, **kwargs):
    return call_matlab_function('lpczz2ar', *args, nout=nout, **kwargs)
