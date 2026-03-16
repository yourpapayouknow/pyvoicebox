
from ._bridge import call_matlab_function

def v_readaif(*args, nout=1, **kwargs):
    return call_matlab_function('v_readaif', *args, nout=nout, **kwargs)
