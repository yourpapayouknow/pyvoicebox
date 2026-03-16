
from ._bridge import call_matlab_function

def soundspeed(*args, nout=1, **kwargs):
    return call_matlab_function('soundspeed', *args, nout=nout, **kwargs)
