
from ._bridge import call_matlab_function

def lin2pcmu(*args, nout=1, **kwargs):
    return call_matlab_function('lin2pcmu', *args, nout=nout, **kwargs)
