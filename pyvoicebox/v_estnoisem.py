
from ._bridge import call_matlab_function

def v_estnoisem(*args, nout=1, **kwargs):
    return call_matlab_function('v_estnoisem', *args, nout=nout, **kwargs)
