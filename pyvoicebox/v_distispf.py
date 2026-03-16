
from ._bridge import call_matlab_function

def v_distispf(*args, nout=1, **kwargs):
    return call_matlab_function('v_distispf', *args, nout=nout, **kwargs)
