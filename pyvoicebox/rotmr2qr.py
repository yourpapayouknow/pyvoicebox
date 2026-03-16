
from ._bridge import call_matlab_function

def rotmr2qr(*args, nout=1, **kwargs):
    return call_matlab_function('rotmr2qr', *args, nout=nout, **kwargs)
