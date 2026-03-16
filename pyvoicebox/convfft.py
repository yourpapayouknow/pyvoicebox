
from ._bridge import call_matlab_function

def convfft(*args, nout=1, **kwargs):
    return call_matlab_function('convfft', *args, nout=nout, **kwargs)
