
from ._bridge import call_matlab_function

def lpczz2cc(*args, nout=1, **kwargs):
    return call_matlab_function('lpczz2cc', *args, nout=nout, **kwargs)
