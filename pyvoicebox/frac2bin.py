
from ._bridge import call_matlab_function

def frac2bin(*args, nout=1, **kwargs):
    return call_matlab_function('frac2bin', *args, nout=nout, **kwargs)
