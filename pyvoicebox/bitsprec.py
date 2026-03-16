
from ._bridge import call_matlab_function

def bitsprec(*args, nout=1, **kwargs):
    return call_matlab_function('bitsprec', *args, nout=nout, **kwargs)
