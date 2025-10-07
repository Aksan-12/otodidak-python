import cv2
import mediapipe as mp
from gtts import gTTS
from playsound import playsound
import os
import threading
import time

class FingerCounter:
    def __init__(self):
        # Inisialisasi MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        # ID untuk ujung jari (thumb, index, middle, ring, pinky)
        self.tip_ids = [4, 8, 12, 16, 20]
        
        # Variabel untuk stabilitas deteksi
        self.last_count = -1
        self.stable_count = 0
        self.stability_threshold = 5  # Perlu 5 frame sama untuk konfirmasi
        
        # Generate file suara untuk angka 0-5
        self.generate_audio_files()
        
    def generate_audio_files(self):
        """Membuat file audio untuk angka 0-5"""
        print("🔊 Membuat file suara...")
        for i in range(6):
            filename = f"angka_{i}.mp3"
            if not os.path.exists(filename):
                try:
                    tts = gTTS(text=str(i), lang='id')
                    tts.save(filename)
                except Exception as e:
                    print(f"⚠️  Gagal membuat suara untuk angka {i}: {e}")
        print("✅ File suara siap!\n")
    
    def play_sound(self, number):
        """Memutar suara di thread terpisah"""
        def play():
            try:
                playsound(f"angka_{number}.mp3")
            except Exception as e:
                print(f"⚠️  Error memutar suara: {e}")
        
        thread = threading.Thread(target=play, daemon=True)
        thread.start()
    
    def count_fingers(self, landmarks):
        """Menghitung jumlah jari yang terangkat"""
        fingers = []
        
        # Ibu jari (logika berbeda karena gerakannya horizontal)
        if landmarks[self.tip_ids[0]].x < landmarks[self.tip_ids[0] - 1].x:
            fingers.append(1)
        else:
            fingers.append(0)
        
        # 4 jari lainnya (cek apakah ujung jari lebih tinggi dari buku jari)
        for id in range(1, 5):
            if landmarks[self.tip_ids[id]].y < landmarks[self.tip_ids[id] - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)
        
        return fingers.count(1)
    
    def cleanup(self):
        """Hapus file audio yang dibuat"""
        print("\n🧹 Membersihkan file sementara...")
        for i in range(6):
            filename = f"angka_{i}.mp3"
            if os.path.exists(filename):
                try:
                    os.remove(filename)
                except:
                    pass

def main():
    counter = FingerCounter()
    cap = cv2.VideoCapture(0)
    
    # Set resolusi kamera
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    print("📹 Kamera aktif!")
    print("👋 Tunjukkan jari Anda ke kamera")
    print("❌ Tekan 'q' untuk keluar\n")
    
    current_finger_count = 0
    
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("⚠️  Tidak dapat membaca frame dari kamera")
            break
        
        # Flip horizontal agar seperti cermin
        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape
        
        # Konversi ke RGB untuk MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = counter.hands.process(rgb_frame)
        
        # Deteksi tangan
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Gambar landmark tangan
                counter.mp_draw.draw_landmarks(
                    frame, 
                    hand_landmarks, 
                    counter.mp_hands.HAND_CONNECTIONS,
                    counter.mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=3),
                    counter.mp_draw.DrawingSpec(color=(255, 0, 255), thickness=2)
                )
                
                # Hitung jari
                landmarks = hand_landmarks.landmark
                current_finger_count = counter.count_fingers(landmarks)
                
                # Stabilitas deteksi
                if current_finger_count == counter.last_count:
                    counter.stable_count += 1
                else:
                    counter.stable_count = 0
                    counter.last_count = current_finger_count
                
                # Jika sudah stabil, mainkan suara
                if counter.stable_count == counter.stability_threshold:
                    counter.play_sound(current_finger_count)
                    print(f"✋ Terdeteksi: {current_finger_count} jari")
        else:
            current_finger_count = 0
            counter.last_count = -1
            counter.stable_count = 0
        
        # Tampilkan informasi di layar
        # Background untuk teks
        cv2.rectangle(frame, (10, 10), (300, 120), (0, 0, 0), -1)
        cv2.rectangle(frame, (10, 10), (300, 120), (0, 255, 0), 2)
        
        # Teks jumlah jari
        cv2.putText(frame, f"Jumlah Jari:", (20, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"{current_finger_count}", (230, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Instruksi
        cv2.putText(frame, "Tekan 'q' untuk keluar", (20, 100), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Tampilkan frame
        cv2.imshow('Sensor Jari Cerdas', frame)
        
        # Keluar jika tekan 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Bersihkan
    cap.release()
    cv2.destroyAllWindows()
    counter.cleanup()
    print("✅ Program selesai!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️  Program dihentikan oleh user")
    except Exception as e:
        print(f"❌ Error: {e}")