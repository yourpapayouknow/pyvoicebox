
from ._bridge import call_matlab_function

def lin2pcma(*args, nout=1, **kwargs):
    return call_matlab_function('lin2pcma', *args, nout=nout, **kwargs)
