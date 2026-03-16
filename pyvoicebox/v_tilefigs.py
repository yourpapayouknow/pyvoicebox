
from ._bridge import call_matlab_function

def v_tilefigs(*args, nout=1, **kwargs):
    return call_matlab_function('v_tilefigs', *args, nout=nout, **kwargs)
