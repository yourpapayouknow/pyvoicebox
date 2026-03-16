
from ._bridge import call_matlab_function

def v_lpcpp2pz(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcpp2pz', *args, nout=nout, **kwargs)
