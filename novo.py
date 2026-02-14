from flask import Flask, render_template, request, Response, send_from_directory
import cv2
import os
import time
from datetime import date

app = Flask(__name__)

# Variáveis para armazenar os dados do formulário
iso = 0
quantity = 0
exposure = 0
delay = 0
camera_exposure = 0
camera_gamma = 0
data = ''

def detect_cameras(max_cameras=10):
    cameras = []
    
    for index in range(max_cameras):
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            cameras.append(index)
            cap.release()
    
    return cameras

if __name__ == "__main__":
    detected_cameras = detect_cameras()
    
    if detected_cameras:
        print("Câmeras detectadas:")
        for cam_id in detected_cameras:
            print(f"ID da câmera: {cam_id} (dispositivo: /dev/video{cam_id})")
    else:
        print("Nenhuma câmera detectada.")

# Função para capturar vídeo da câmera `video1`
def gen_frames():
    camera_index = 0  # Usar video1
    camera = cv2.VideoCapture(camera_index, cv2.CAP_V4L2)
    if not camera.isOpened():
        raise RuntimeError("Não foi possível abrir a câmera.")

    try:
        while True:
            camera.set(cv2.CAP_PROP_EXPOSURE, float(camera_exposure))
            camera.set(cv2.CAP_PROP_GAMMA, float(camera_gamma))
            success, frame = camera.read()
            if not success:
                break
            else:
                ret, buffer = cv2.imencode('.jpg', frame)
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')
    finally:
        camera.release()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/submit', methods=['POST'])
def submit():
    global iso, quantity, exposure, delay, data
    try:
        data = f'Sessão_{date.today()}'
        tempodamaquina = {1: 36, 2: 39, 3: 41, 4: 42, 5: 43, 6: 44, 8: 45, 10: 46, 13: 47, 15: 48, 20: 49, 25: 50, 30: 51}
        
        iso = str(request.form.get('iso'))
        quantity = int(request.form.get('quantity'))
        exposure = float(request.form.get('exposure'))
        delay = int(request.form.get('delay'))
        tempo2 = str(tempodamaquina.get(int(exposure), 36))
        
        os.makedirs(f'capturas/{data}', exist_ok=True)
        os.system('pkill -INT gphoto2')
        time.sleep(0.1)
        os.system('gphoto2 --auto-detect')
        os.system(f'gphoto2 --set-config iso={iso}')
        os.system(f'gphoto2 --set-config shutterspeed={tempo2}')
        
        while quantity > 0:
            os.system(f'cd capturas/{data} && gphoto2 --capture-image-and-download')
            time.sleep(int(exposure) + delay)
            quantity -= 1

    except ValueError:
        return "Invalid input", 400

    return render_template('index.html')

@app.route('/last_image')
def last_image():
    global data
    directory = 'capturas'
    abs_directory = os.path.abspath(directory)
    
    if not os.path.exists(abs_directory):
        return "Capturas directory not found", 404
    
    dados = f'{abs_directory}/{data}'
    
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.nef']
    files = [f for f in os.listdir(dados) if os.path.splitext(f)[1].lower() in valid_extensions]
    
    if not files:
        return "No images found", 404
    
    files = sorted(files, key=lambda x: os.path.getmtime(os.path.join(dados, x)))
    last_file = files[-1]
    
    return send_from_directory(dados, last_file)

@app.route('/update_camera_settings', methods=['POST'])
def update_camera_settings():
    global camera_exposure, camera_gamma
    try:
        camera_exposure = float(request.form.get('exposure', default=0))
        camera_gamma = float(request.form.get('gamma', default=0))
    except ValueError:
        return "Invalid input", 400
    return "Camera settings updated"

if __name__ == '__main__':
    os.makedirs('capturas', exist_ok=True)
    app.run(host='0.0.0.0', port=5000)


