
from ._bridge import call_matlab_function

def spgrambw(*args, nout=1, **kwargs):
    return call_matlab_function('spgrambw', *args, nout=nout, **kwargs)
