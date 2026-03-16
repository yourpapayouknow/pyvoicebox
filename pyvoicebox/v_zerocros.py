
from ._bridge import call_matlab_function

def v_zerocros(*args, nout=1, **kwargs):
    return call_matlab_function('v_zerocros', *args, nout=nout, **kwargs)
