
from ._bridge import call_matlab_function

def vonmisespdf(*args, nout=1, **kwargs):
    return call_matlab_function('vonmisespdf', *args, nout=nout, **kwargs)
