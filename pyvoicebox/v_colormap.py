
from ._bridge import call_matlab_function

def v_colormap(*args, nout=1, **kwargs):
    return call_matlab_function('v_colormap', *args, nout=nout, **kwargs)
