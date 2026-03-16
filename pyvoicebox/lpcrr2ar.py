
from ._bridge import call_matlab_function

def lpcrr2ar(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrr2ar', *args, nout=nout, **kwargs)
