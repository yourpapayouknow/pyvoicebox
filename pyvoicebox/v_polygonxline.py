
from ._bridge import call_matlab_function

def v_polygonxline(*args, nout=1, **kwargs):
    return call_matlab_function('v_polygonxline', *args, nout=nout, **kwargs)
