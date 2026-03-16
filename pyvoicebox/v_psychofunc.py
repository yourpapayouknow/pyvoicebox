
from ._bridge import call_matlab_function

def v_psychofunc(*args, nout=1, **kwargs):
    return call_matlab_function('v_psychofunc', *args, nout=nout, **kwargs)
