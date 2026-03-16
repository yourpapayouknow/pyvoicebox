
from ._bridge import call_matlab_function

def gaussmixt(*args, nout=1, **kwargs):
    return call_matlab_function('gaussmixt', *args, nout=nout, **kwargs)
