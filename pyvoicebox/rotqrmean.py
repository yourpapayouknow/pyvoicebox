
from ._bridge import call_matlab_function

def rotqrmean(*args, nout=1, **kwargs):
    return call_matlab_function('rotqrmean', *args, nout=nout, **kwargs)
