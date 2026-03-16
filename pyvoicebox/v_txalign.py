
from ._bridge import call_matlab_function

def v_txalign(*args, nout=1, **kwargs):
    return call_matlab_function('v_txalign', *args, nout=nout, **kwargs)
