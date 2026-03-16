
from ._bridge import call_matlab_function

def estnoiseg(*args, nout=1, **kwargs):
    return call_matlab_function('estnoiseg', *args, nout=nout, **kwargs)
