
from ._bridge import call_matlab_function

def v_qrabs(*args, nout=1, **kwargs):
    return call_matlab_function('v_qrabs', *args, nout=nout, **kwargs)
