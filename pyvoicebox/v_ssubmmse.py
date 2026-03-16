
from ._bridge import call_matlab_function

def v_ssubmmse(*args, nout=1, **kwargs):
    return call_matlab_function('v_ssubmmse', *args, nout=nout, **kwargs)
