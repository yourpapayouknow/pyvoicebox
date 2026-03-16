
from ._bridge import call_matlab_function

def v_polygonwind(*args, nout=1, **kwargs):
    return call_matlab_function('v_polygonwind', *args, nout=nout, **kwargs)
