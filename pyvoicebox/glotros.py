
from ._bridge import call_matlab_function

def glotros(*args, nout=1, **kwargs):
    return call_matlab_function('glotros', *args, nout=nout, **kwargs)
