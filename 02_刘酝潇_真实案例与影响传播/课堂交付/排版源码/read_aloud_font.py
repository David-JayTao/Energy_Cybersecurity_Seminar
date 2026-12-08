from io import BytesIO
from struct import pack
from fontTools import subset
from fontTools.ttLib import TTFont

def eot(font, chars):
    assert font['OS/2'].fsType == 0
    missing = chars - font.getBestCmap().keys()
    assert not missing, missing
    options = subset.Options()
    options.name_IDs = ['*']
    subsetting = subset.Subsetter(options=options)
    subsetting.populate(unicodes=chars)
    subsetting.subset(font)
    stream = BytesIO()
    font.save(stream)
    data = stream.getvalue()
    font = TTFont(BytesIO(data))
    os = font['OS/2']
    header = pack('<4I', 0, len(data), 0x20001, 0) + bytes(vars(os.panose).values())
    header += pack('<BBIHH', 1, 0, os.usWeightClass, 0, 0x504C)
    header += pack('<11I', os.ulUnicodeRange1, os.ulUnicodeRange2, os.ulUnicodeRange3,
                   os.ulUnicodeRange4, os.ulCodePageRange1, os.ulCodePageRange2,
                   font['head'].checkSumAdjustment, 0, 0, 0, 0)
    for index in (1, 2, 5, 4):
        name = font['name'].getDebugName(index).encode('utf-16le')
        header += pack('<HH', 0, len(name)) + name
    header += pack('<HH', 0, 0)
    return pack('<I', len(header)+len(data))+header[4:]+data
