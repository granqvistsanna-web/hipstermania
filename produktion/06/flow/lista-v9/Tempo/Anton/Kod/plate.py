from polish import *
srt()
sp.run(['node',p/'High-five-bred/Kod/text.cjs',Path('caption').resolve()],check=True)
sp.run(['node',code/'bord.cjs',p],check=True)
sp.run(['node',code/'meddelanden.cjs',Path.cwd(),p],check=True)
sp.run(['node',code/'hand.cjs'],check=True)
