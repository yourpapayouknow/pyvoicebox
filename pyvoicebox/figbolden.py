
from ._bridge import call_matlab_function

def figbolden(*args, nout=1, **kwargs):
    return call_matlab_function('figbolden', *args, nout=nout, **kwargs)
