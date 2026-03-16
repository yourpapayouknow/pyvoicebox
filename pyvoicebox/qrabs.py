
from ._bridge import call_matlab_function

def qrabs(*args, nout=1, **kwargs):
    return call_matlab_function('qrabs', *args, nout=nout, **kwargs)
