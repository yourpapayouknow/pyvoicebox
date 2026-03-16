
from ._bridge import call_matlab_function

def lpcpp2pz(*args, nout=1, **kwargs):
    return call_matlab_function('lpcpp2pz', *args, nout=nout, **kwargs)
