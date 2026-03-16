
from ._bridge import call_matlab_function

def v_dualdiag(*args, nout=1, **kwargs):
    return call_matlab_function('v_dualdiag', *args, nout=nout, **kwargs)
