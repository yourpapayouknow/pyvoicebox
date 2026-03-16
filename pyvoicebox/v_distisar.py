
from ._bridge import call_matlab_function

def v_distisar(*args, nout=1, **kwargs):
    return call_matlab_function('v_distisar', *args, nout=nout, **kwargs)
