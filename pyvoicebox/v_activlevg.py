
from ._bridge import call_matlab_function

def v_activlevg(*args, nout=1, **kwargs):
    return call_matlab_function('v_activlevg', *args, nout=nout, **kwargs)
