
from ._bridge import call_matlab_function

def estnoisem(*args, nout=1, **kwargs):
    return call_matlab_function('estnoisem', *args, nout=nout, **kwargs)
