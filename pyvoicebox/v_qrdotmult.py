
from ._bridge import call_matlab_function

def v_qrdotmult(*args, nout=1, **kwargs):
    return call_matlab_function('v_qrdotmult', *args, nout=nout, **kwargs)
