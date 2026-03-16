
from ._bridge import call_matlab_function

def v_rotmr2qr(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotmr2qr', *args, nout=nout, **kwargs)
