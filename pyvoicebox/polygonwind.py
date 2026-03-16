
from ._bridge import call_matlab_function

def polygonwind(*args, nout=1, **kwargs):
    return call_matlab_function('polygonwind', *args, nout=nout, **kwargs)
