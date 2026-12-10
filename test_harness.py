from websocket import create_connection
from threading import Thread
import json 

# Test address (with test.json):
# "wss://ws.postman-echo.com/raw"
# "wss://noxengine.local:8000/ws"

ADDRESS = "noxengine.local"
INPUTFILE = "config_ex.json"
OUTPUTFILE = "config_out.json"

def run_command(ws, input_json, output_json):
    try:
        with open(input_json, "r") as f:
            input_data = json.load(f)
            cmd = json.dumps(input_data)
        ws.send(cmd)
        print('Sending {}'.format(cmd))
    except Exception as e:
        print("Error reading '{input_json}': {e}")

    def recv_run(*args):
        res = ws.recv()
        print('Received {}'.format(res))
        output_data = json.loads(res)
        try:
            with open(output_json, 'w') as f:
                json.dump(output_data, f)
        except Exception as e:
                print("Error writing to '{output_json}': {e}")
    
    recv_thread = Thread(target=recv_run)
    recv_thread.start()

    recv_thread.join()
    ws.close()

    # FUTURE REQUIREMENT: check if output matches expectations

if __name__ == '__main__':
    wsapp = create_connection(ADDRESS)
    run_command(wsapp, INPUTFILE, OUTPUTFILE)
