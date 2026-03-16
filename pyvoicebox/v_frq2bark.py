
from ._bridge import call_matlab_function

def v_frq2bark(*args, nout=1, **kwargs):
    return call_matlab_function('v_frq2bark', *args, nout=nout, **kwargs)
