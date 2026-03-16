
from ._bridge import call_matlab_function

def v_sort(*args, nout=1, **kwargs):
    return call_matlab_function('v_sort', *args, nout=nout, **kwargs)
