
from ._bridge import call_matlab_function

def v_bitsprec(*args, nout=1, **kwargs):
    return call_matlab_function('v_bitsprec', *args, nout=nout, **kwargs)
