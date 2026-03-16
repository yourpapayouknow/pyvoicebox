
from ._bridge import call_matlab_function

def v_specsub(*args, nout=1, **kwargs):
    return call_matlab_function('v_specsub', *args, nout=nout, **kwargs)
