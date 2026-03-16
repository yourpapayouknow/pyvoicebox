
from ._bridge import call_matlab_function

def rotqr2eu(*args, nout=1, **kwargs):
    return call_matlab_function('rotqr2eu', *args, nout=nout, **kwargs)
