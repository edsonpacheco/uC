from machine import Pin, Timer
import time

led = Pin(15, Pin.OUT)
timer = Timer(-1)
rapido = False   # começa lento (1000 ms)

def piscar(t):
    # o timer só troca o estado do LED
    led.toggle()

def trocar_velocidade():
    # sem global, rapido vira variável local
    # e "rapido = not rapido" dá erro
    global rapido
    rapido = not rapido
    # desliga o timer e liga com o novo período
    timer.deinit()
    timer.init(period=100 if rapido else 1000,
               mode=Timer.PERIODIC, callback=piscar)
    print("rápido (100 ms)" if rapido
          else "lento (1000 ms)")

# começa lento: pisca a cada 1000 ms
timer.init(period=1000, mode=Timer.PERIODIC,
           callback=piscar)
print("lento (1000 ms)")

while True:
    time.sleep(5)          # a cada 5 s...
    trocar_velocidade()    # ...troca o pisca
