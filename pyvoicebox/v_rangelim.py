
from ._bridge import call_matlab_function

def v_rangelim(*args, nout=1, **kwargs):
    return call_matlab_function('v_rangelim', *args, nout=nout, **kwargs)
