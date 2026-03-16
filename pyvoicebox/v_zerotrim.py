
from ._bridge import call_matlab_function

def v_zerotrim(*args, nout=1, **kwargs):
    return call_matlab_function('v_zerotrim', *args, nout=nout, **kwargs)
