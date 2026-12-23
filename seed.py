from urllib.request import urlopen
import hashlib,io,zipfile,pathlib
url='https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797832421911-twiggy_genie_v1.zip'
data=urlopen(url,timeout=40).read()
if hashlib.sha256(data).hexdigest()!='c05d33d4d9099778d618b759b38c6c995690047e83b50cb12ba56ad35ce5c68f':raise ValueError('Unexpected dataset version')
with zipfile.ZipFile(io.BytesIO(data)) as z:
    for name in ['restaurants.json','dishes.json','intents.json','README.md']:
        path=pathlib.Path('twiggy_genie_v1')/name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(z.read(path.as_posix()))

# Download only the fixed catalogue of illustrative images.
import json
from concurrent.futures import ThreadPoolExecutor
def fetch_image(item):
    name,url=item
    target=pathlib.Path('photos')/(name+'.jpg')
    if target.exists():return
    try:
        image=urlopen(url,timeout=15).read()
        if image.startswith(b'\xff\xd8'):target.write_bytes(image)
    except OSError:print('Photo unavailable:',name)
pathlib.Path('photos').mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(fetch_image,json.loads(pathlib.Path('photos.json').read_text()).items()))
