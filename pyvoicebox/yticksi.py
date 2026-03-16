
from ._bridge import call_matlab_function

def yticksi(*args, nout=1, **kwargs):
    return call_matlab_function('yticksi', *args, nout=nout, **kwargs)
