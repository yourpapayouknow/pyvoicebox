
from ._bridge import call_matlab_function

def v_entropy(*args, nout=1, **kwargs):
    return call_matlab_function('v_entropy', *args, nout=nout, **kwargs)
