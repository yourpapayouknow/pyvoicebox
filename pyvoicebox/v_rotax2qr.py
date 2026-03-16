
from ._bridge import call_matlab_function

def v_rotax2qr(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotax2qr', *args, nout=nout, **kwargs)
