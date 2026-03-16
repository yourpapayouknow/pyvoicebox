
from ._bridge import call_matlab_function

def rotqrvec(*args, nout=1, **kwargs):
    return call_matlab_function('rotqrvec', *args, nout=nout, **kwargs)
