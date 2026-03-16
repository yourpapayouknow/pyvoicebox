
from ._bridge import call_matlab_function

def v_estnoiseg(*args, nout=1, **kwargs):
    return call_matlab_function('v_estnoiseg', *args, nout=nout, **kwargs)
