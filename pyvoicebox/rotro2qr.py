
from ._bridge import call_matlab_function

def rotro2qr(*args, nout=1, **kwargs):
    return call_matlab_function('rotro2qr', *args, nout=nout, **kwargs)
