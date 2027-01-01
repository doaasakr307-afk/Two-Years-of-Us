from PIL import Image, ImageOps
import glob
U='/mnt/user-data/uploads/'
M={'4_48_37':'mall','4_28_38':'evening','4_28_23':'graduation','4_27_30':'palms','4_27_15':'pout','4_26_56':'pink','4_26_32':'cafe','4_26_16':'ride'}
for k,n in M.items():
    im=Image.open(glob.glob(U+'*'+k+'*')[0]); icc=im.info.get('icc_profile')
    im=ImageOps.exif_transpose(im).convert('RGB')
    # resize/re-encode only: no cropping, filters or retouching
    im.save(f'public/images/{n}.webp',quality=86,method=6,icc_profile=icc)
    print(n,im.size)
