import subprocess
def interface(*inputs):
    dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
    dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
    dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
    if len(inputs) == 0:
        subprocess.run(dust_pre)
    elif len(inputs)==1:
        name = inputs[0]
        subprocess.run("{dust_pre} {name}")
    else:
        print("too many inputs")

    return 0
interface()

