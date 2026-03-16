
from ._bridge import call_matlab_function

def stdspectrum(*args, nout=1, **kwargs):
    return call_matlab_function('stdspectrum', *args, nout=nout, **kwargs)
