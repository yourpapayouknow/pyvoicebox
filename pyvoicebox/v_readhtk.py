
from ._bridge import call_matlab_function

def v_readhtk(*args, nout=1, **kwargs):
    return call_matlab_function('v_readhtk', *args, nout=nout, **kwargs)
