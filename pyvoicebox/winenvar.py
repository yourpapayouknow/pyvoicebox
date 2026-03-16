
from ._bridge import call_matlab_function

def winenvar(*args, nout=1, **kwargs):
    return call_matlab_function('winenvar', *args, nout=nout, **kwargs)
