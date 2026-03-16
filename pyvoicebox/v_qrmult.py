
from ._bridge import call_matlab_function

def v_qrmult(*args, nout=1, **kwargs):
    return call_matlab_function('v_qrmult', *args, nout=nout, **kwargs)
