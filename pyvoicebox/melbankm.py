
from ._bridge import call_matlab_function

def melbankm(*args, nout=1, **kwargs):
    return call_matlab_function('melbankm', *args, nout=nout, **kwargs)
