
from ._bridge import call_matlab_function

def rotro2pl(*args, nout=1, **kwargs):
    return call_matlab_function('rotro2pl', *args, nout=nout, **kwargs)
