
from ._bridge import call_matlab_function

def v_readwav(*args, nout=1, **kwargs):
    return call_matlab_function('v_readwav', *args, nout=nout, **kwargs)
