
from ._bridge import call_matlab_function

def v_schmitt(*args, nout=1, **kwargs):
    return call_matlab_function('v_schmitt', *args, nout=nout, **kwargs)
