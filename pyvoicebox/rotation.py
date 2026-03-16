
from ._bridge import call_matlab_function

def rotation(*args, nout=1, **kwargs):
    return call_matlab_function('rotation', *args, nout=nout, **kwargs)
