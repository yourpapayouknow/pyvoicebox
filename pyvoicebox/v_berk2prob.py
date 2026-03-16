
from ._bridge import call_matlab_function

def v_berk2prob(*args, nout=1, **kwargs):
    return call_matlab_function('v_berk2prob', *args, nout=nout, **kwargs)
