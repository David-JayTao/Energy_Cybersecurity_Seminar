from zipfile import ZipFile
from io import BytesIO
from struct import unpack_from
from fontTools.ttLib import TTFont
import sys
with ZipFile(sys.argv[1]) as z:
 for n in (x for x in z.namelist() if x.startswith('ppt/fonts/')):
    b=z.read(n)
    size, payload, version, flags=unpack_from('<4I',b)
    data=b[-payload:]
    print(n,hex(version),hex(flags),hex(unpack_from('<H',b,32)[0]),data[:8])
    try:
        f=TTFont(BytesIO(data))
        print(f['name'].getBestFamilyName(),f['name'].getBestSubFamilyName(),len(f.getBestCmap()),hex(f['OS/2'].fsType))
    except Exception as e: print(e)
