
from ._bridge import call_matlab_function

def v_roteu2qr(*args, nout=1, **kwargs):
    return call_matlab_function('v_roteu2qr', *args, nout=nout, **kwargs)
