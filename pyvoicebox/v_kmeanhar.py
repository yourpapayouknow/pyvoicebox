
from ._bridge import call_matlab_function

def v_kmeanhar(*args, nout=1, **kwargs):
    return call_matlab_function('v_kmeanhar', *args, nout=nout, **kwargs)
