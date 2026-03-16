
from ._bridge import call_matlab_function

def v_readsph(*args, nout=1, **kwargs):
    return call_matlab_function('v_readsph', *args, nout=nout, **kwargs)
