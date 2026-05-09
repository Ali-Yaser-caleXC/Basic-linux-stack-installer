# this is script source code can you read this


import os
import colorama
from colorama import Fore, Back, Style, init
print(Style.BRIGHT + "Script is runing!")

print(r""" 

______           _         _     _                     _____ _             _       _           _        _ _           
| ___ \         (_)       | |   (_)                   /  ___| |           | |     (_)         | |      | | |          
| |_/ / __ _ ___ _  ___   | |    _ _ __  _   ___  __  \ `--.| |_ __ _  ___| | __   _ _ __  ___| |_ __ _| | | ___ _ __ 
| ___ \/ _` / __| |/ __|  | |   | | '_ \| | | \ \/ /   `--. \ __/ _` |/ __| |/ /  | | '_ \/ __| __/ _` | | |/ _ \ '__|
| |_/ / (_| \__ \ | (__   | |___| | | | | |_| |>  <   /\__/ / || (_| | (__|   <   | | | | \__ \ || (_| | | |  __/ |   
\____/ \__,_|___/_|\___|  \_____/_|_| |_|\__,_/_/\_\  \____/ \__\__,_|\___|_|\_\  |_|_| |_|___/\__\__,_|_|_|\___|_|   
                                                                                                                      
                                                                                                                       
      
  """)


input("Press Enter to continue or random key... ")

print("Downloading Stack...")
os.system("sudo apt install wget -y")
os.system("sudo apt install git -y")
os.system("sudo apt install flatpak -y")
os.system("sudo apt install curl -y")
print("installing Gimp")
os.system("sudo apt install gimp -y")
print("installing libreoffice")
os.system("sudo apt install libreoffice -y")
print("installing vlc")
os.system("sudo apt install vlc -y")
print("installing only office")
os.system("""mkdir -p -m 700 ~/.gnupg
gpg --no-default-keyring --keyring gnupg-ring:/tmp/onlyoffice.gpg --keyserver hkp://keyserver.ubuntu.com:80 --recv-keys CB2DE8E5
chmod 644 /tmp/onlyoffice.gpg
sudo chown root:root /tmp/onlyoffice.gpg
sudo mv /tmp/onlyoffice.gpg /usr/share/keyrings/onlyoffice.gpg""")

os.system("echo 'deb [signed-by=/usr/share/keyrings/onlyoffice.gpg] https://download.onlyoffice.com/repo/debian squeeze main' | sudo tee -a /etc/apt/sources.list.d/onlyoffice.list")

os.system("sudo apt-get update")

os.system("sudo apt-get install onlyoffice-desktopeditors -y")
print("installing Google-Chrome")
os.system("wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb")
os.system("sudo apt install ./google-chrome-stable_current_amd64.deb -y")
os.system("""sudo apt update
sudo apt install software-properties-common apt-transport-https wget gpg
""")
os.system("rm google-chrome-stable_current_amd64.deb")
print("installing Vs-code")
os.system("""wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
sudo install -D -o root -g root -m 644 packages.microsoft.gpg /etc/apt/keyrings/packages.microsoft.gpg
sh sudo -c 'echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/keyrings/packages.microsoft.gpg] https://packages.microsoft.com/repos/code stable main" > /etc/apt/sources.list.d/vscode.list'
rm -f packages.microsoft.gpg
""")

os.system("""sudo apt update
sudo apt install code
""")


kali = input("install basic kali-tools y or n ")

if kali == "y":
    print(r""".__                 __         .__  .__  .__                  __           .__  .__            __                .__          
|__| ____   _______/  |______  |  | |  | |__| ____    ____   |  | _______  |  | |__|         _/  |_  ____   ____ |  |   ______
|  |/    \ /  ___/\   __\__  \ |  | |  | |  |/    \  / ___\  |  |/ /\__  \ |  | |  |  ______ \   __\/  _ \ /  _ \|  |  /  ___/
|  |   |  \\___ \  |  |  / __ \|  |_|  |_|  |   |  \/ /_/  > |    <  / __ \|  |_|  | /_____/  |  | (  <_> |  <_> )  |__\___ \ 
|__|___|  /____  > |__| (____  /____/____/__|___|  /\___  /  |__|_ \(____  /____/__|          |__|  \____/ \____/|____/____  >
        \/     \/            \/                  \//_____/        \/     \/                                                \/ """)
    os.system("sudo apt install nmap -y")
    os.system("sudo apt install wireshark -y")
    os.system("sudo apt install aircrack-ng -y")
    os.system("sudo apt install hydra -y")
else:
    print("ok installation finsed")


game = input("install Game tools y or n ")

if game == "y":
    print(r"""  _[]           _        _ _ _                ____                        _              _     
 |_ _|_ __  ___| |_ __ _| | (_)_ __   __ _   / ___| __ _ _ __ ___   ___  | |_ ___   ___ | |___ 
  | || '_ \/ __| __/ _` | | | | '_ \ / _` | | |  _ / _` | '_ ` _ \ / _ \ | __/ _ \ / _ \| / __|
  | || | | \__ \ || (_| | | | | | | | (_| | | |_| | (_| | | | | | |  __/ | || (_) | (_) | \__ \
 |___|_| |_|___/\__\__,_|_|_|_|_| |_|\__, |  \____|\__,_|_| |_| |_|\___|  \__\___/ \___/|_|___/
                                     |___/                                                     """)

    
    os.system("flatpak install flathub net.lutris.Lutris -y")
    os.system("flatpak install flathub com.heroicgameslauncher.hgl -y")



print('**Stack Downloaded**')

# this project licenced by LGPLv2.1 
