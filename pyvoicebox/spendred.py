
from ._bridge import call_matlab_function

def spendred(*args, nout=1, **kwargs):
    return call_matlab_function('spendred', *args, nout=nout, **kwargs)
