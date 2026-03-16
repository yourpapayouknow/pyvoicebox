
from ._bridge import call_matlab_function

def v_readcnx(*args, nout=1, **kwargs):
    return call_matlab_function('v_readcnx', *args, nout=nout, **kwargs)
