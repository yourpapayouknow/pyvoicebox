
from ._bridge import call_matlab_function

def v_rotro2qr(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotro2qr', *args, nout=nout, **kwargs)
