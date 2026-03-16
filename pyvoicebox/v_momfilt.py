
from ._bridge import call_matlab_function

def v_momfilt(*args, nout=1, **kwargs):
    return call_matlab_function('v_momfilt', *args, nout=nout, **kwargs)
