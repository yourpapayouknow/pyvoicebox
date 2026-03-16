
from ._bridge import call_matlab_function

def rotro2eu(*args, nout=1, **kwargs):
    return call_matlab_function('rotro2eu', *args, nout=nout, **kwargs)
