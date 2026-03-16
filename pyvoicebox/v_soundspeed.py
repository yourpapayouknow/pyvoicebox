
from ._bridge import call_matlab_function

def v_soundspeed(*args, nout=1, **kwargs):
    return call_matlab_function('v_soundspeed', *args, nout=nout, **kwargs)
