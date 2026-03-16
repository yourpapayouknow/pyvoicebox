
from ._bridge import call_matlab_function

def sone2phon(*args, nout=1, **kwargs):
    return call_matlab_function('sone2phon', *args, nout=nout, **kwargs)
