
from ._bridge import call_matlab_function

def v_quadpeak(*args, nout=1, **kwargs):
    return call_matlab_function('v_quadpeak', *args, nout=nout, **kwargs)
