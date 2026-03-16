
from ._bridge import call_matlab_function

def v_sigma(*args, nout=1, **kwargs):
    return call_matlab_function('v_sigma', *args, nout=nout, **kwargs)
