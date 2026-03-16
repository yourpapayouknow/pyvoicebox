
from ._bridge import call_matlab_function

def v_spgrambw(*args, nout=1, **kwargs):
    return call_matlab_function('v_spgrambw', *args, nout=nout, **kwargs)
