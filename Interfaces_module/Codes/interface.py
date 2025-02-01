import subprocess

def interface():
    # interface() function runs the executables of DUST using the subprocess library after the input file creation
    # inputs: none
    # outputs: files with the solver and post-processing executables
  
    # dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
    # dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
    # dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
    dust_pre = "dust_pre"
    dust = "dust"
    dust_post = "dust_post"
    
    subprocess.run(dust_pre)
    subprocess.run(dust)
    subprocess.run(dust_post)

interface()