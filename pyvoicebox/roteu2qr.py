
from ._bridge import call_matlab_function

def roteu2qr(*args, nout=1, **kwargs):
    return call_matlab_function('roteu2qr', *args, nout=nout, **kwargs)
