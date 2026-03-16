
from ._bridge import call_matlab_function

def v_rotro2pl(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotro2pl', *args, nout=nout, **kwargs)
