import time
print('test_server: started')
try:
    time.sleep(600)
except KeyboardInterrupt:
    print('test_server: interrupted')
print('test_server: exiting')
