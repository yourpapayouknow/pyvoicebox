
from ._bridge import call_matlab_function

def v_randiscr(*args, nout=1, **kwargs):
    return call_matlab_function('v_randiscr', *args, nout=nout, **kwargs)
