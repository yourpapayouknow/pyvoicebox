
from ._bridge import call_matlab_function

def v_lpcar2ff(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcar2ff', *args, nout=nout, **kwargs)
