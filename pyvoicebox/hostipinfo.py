
from ._bridge import call_matlab_function

def hostipinfo(*args, nout=1, **kwargs):
    return call_matlab_function('hostipinfo', *args, nout=nout, **kwargs)
