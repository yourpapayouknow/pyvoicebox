
from ._bridge import call_matlab_function

def v_writehtk(*args, nout=1, **kwargs):
    return call_matlab_function('v_writehtk', *args, nout=nout, **kwargs)
