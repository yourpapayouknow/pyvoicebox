
from ._bridge import call_matlab_function

def v_ppmvu(*args, nout=1, **kwargs):
    return call_matlab_function('v_ppmvu', *args, nout=nout, **kwargs)
