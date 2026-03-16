
from ._bridge import call_matlab_function

def v_dypsa(*args, nout=1, **kwargs):
    return call_matlab_function('v_dypsa', *args, nout=nout, **kwargs)
