
from ._bridge import call_matlab_function

def rotqc2qr(*args, nout=1, **kwargs):
    return call_matlab_function('rotqc2qr', *args, nout=nout, **kwargs)
