import mido
import serial
import time
import sys

if len(sys.argv) == 4:
    SERIAL_PORT = sys.argv[1]
    BAUDRATE = int(sys.argv[2])
    MIDI_FILE = sys.argv[3]
else:
    SERIAL_PORT = "/dev/ttyUSB0"
    BAUDRATE = 115200
    MIDI_FILE = "main.mid"

def p_midi(midi_path):
    try:
        mid = mido.MidiFile(midi_path)
    except FileNotFoundError:
        print(f"找不到文件 {midi_path} 喵")
        return []

    ticks_per_beat = mid.ticks_per_beat
    tempo = 500000
    all_notes = []

    for i, track in enumerate(mid.tracks):
        channel_id = i % 2 
        abs_time = 0
        active_notes = {}
        for msg in track:
            abs_time += msg.time
            if msg.type == 'set_tempo':
                tempo = msg.tempo
                    
            is_hi_hat = hasattr(msg, 'note') and msg.note in [42, 44]
            is_perc_channel = hasattr(msg, 'channel') and msg.channel == 9
            
            if 'is_perc_channel' in locals() and (is_perc_channel or is_hi_hat):
                continue

            if msg.type == 'note_on' and msg.velocity > 0:
                active_notes[msg.note] = abs_time
            elif msg.type == 'note_off' or (msg.type == 'note_on' and msg.velocity == 0):
                if msg.note in active_notes:
                    start_tick = active_notes.pop(msg.note)
                    ms_time = (start_tick * (tempo / ticks_per_beat)) / 1000
                    duration = ((abs_time - start_tick) * (tempo / ticks_per_beat)) / 1000
                    
                    if duration < 5: continue 
                    
                    freq = 440.0 * (2.0 ** ((msg.note - 69) / 12.0))
                    if 200 < freq < 5000:
                        all_notes.append((int(ms_time), int(freq), int(duration), channel_id))
    
    all_notes.sort(key=lambda x: x[0])
    return all_notes

def play_m(notes, ser):
    start_time = time.perf_counter()
    look_ahead_ms = 5 

    for start_ms, freq, dur, ch in notes:
        target = start_time + (start_ms - look_ahead_ms) / 1000.0
        
        while time.perf_counter() < target:
            if start_ms > 100:
                time.sleep(0.0001)
        
        ser.write(f"PLAY {freq} {dur} {ch}\n".encode())
        
        if ser.out_waiting > 32:
            pass 

def main():
    print(f"正在解析 {MIDI_FILE} 喵")
    notes = p_midi(MIDI_FILE)
    if not notes:
        print("解析失败喵")
        return
    print(f"解析成功喵,共 {len(notes)} 个音符喵")

    try:
        ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=0.01, write_timeout=0.01)
        time.sleep(2) 
        print(f"已连接串口 {SERIAL_PORT} 喵")
    except Exception as e:
        print(f"无法连接串口 {SERIAL_PORT}喵,报错：{e}")
        return

    try:
        print("开始播放喵,Ctrl+C退出喵")
        play_m(notes, ser)
    except KeyboardInterrupt:
        pass
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("播放结束，串口关闭喵")

if __name__ == "__main__":
    main()