
from ._bridge import call_matlab_function

def rotax2qr(*args, nout=1, **kwargs):
    return call_matlab_function('rotax2qr', *args, nout=nout, **kwargs)
