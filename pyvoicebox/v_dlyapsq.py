
from ._bridge import call_matlab_function

def v_dlyapsq(*args, nout=1, **kwargs):
    return call_matlab_function('v_dlyapsq', *args, nout=nout, **kwargs)
