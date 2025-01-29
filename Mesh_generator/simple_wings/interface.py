import subprocess
def interface(name):
    dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
    dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
    dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
    if len(name) == 0:
        subprocess.run(dust_pre)
        subprocess.run(dust)
        subprocess.run(dust_post)
    else:
        subprocess.run([dust_pre, name])
        subprocess.run(dust)
        subprocess.run(dust_post)
    return 0
interface("dust_pre.in")

