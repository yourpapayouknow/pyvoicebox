
from ._bridge import call_matlab_function

def v_melbankm(*args, nout=1, **kwargs):
    return call_matlab_function('v_melbankm', *args, nout=nout, **kwargs)
