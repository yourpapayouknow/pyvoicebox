
from ._bridge import call_matlab_function

def v_gammalns(*args, nout=1, **kwargs):
    return call_matlab_function('v_gammalns', *args, nout=nout, **kwargs)
