
from ._bridge import call_matlab_function

def v_mos2pesq(*args, nout=1, **kwargs):
    return call_matlab_function('v_mos2pesq', *args, nout=nout, **kwargs)
