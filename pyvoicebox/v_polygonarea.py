
from ._bridge import call_matlab_function

def v_polygonarea(*args, nout=1, **kwargs):
    return call_matlab_function('v_polygonarea', *args, nout=nout, **kwargs)
