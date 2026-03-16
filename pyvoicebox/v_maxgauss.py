
from ._bridge import call_matlab_function

def v_maxgauss(*args, nout=1, **kwargs):
    return call_matlab_function('v_maxgauss', *args, nout=nout, **kwargs)
