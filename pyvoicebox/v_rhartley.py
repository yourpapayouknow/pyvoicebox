
from ._bridge import call_matlab_function

def v_rhartley(*args, nout=1, **kwargs):
    return call_matlab_function('v_rhartley', *args, nout=nout, **kwargs)
