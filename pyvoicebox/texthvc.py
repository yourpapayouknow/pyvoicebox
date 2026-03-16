
from ._bridge import call_matlab_function

def texthvc(*args, nout=1, **kwargs):
    return call_matlab_function('texthvc', *args, nout=nout, **kwargs)
