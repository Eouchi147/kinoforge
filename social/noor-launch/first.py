"""The first picture of a film is what a phone shows while it slides in, so it must not be black. The shot-plan films drawn before 27 Dec 2026 open with .3 s of light coming up (noor-films/long/finish.py; its new films open at once).
light(film) -> an ffmpeg video filter that gives those seven frames their light back and holds the fourth for the first three, or '' when the film opens bright. first.py <in.mp4> <out.mp4> does it to a file."""
import subprocess, sys
def means(p, n=9):
    x = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-frames:v', str(n), '-vf', 'scale=54:96,format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout; k = 54 * 96; return [sum(x[i * k:(i + 1) * k]) / k for i in range(len(x) // k)]
def light(p, fps=24):
    m = means(p)
    if m[0] > .45 * m[-1] or m[-1] < 8: return ''  # opens bright, or is a night all along
    s = lambda n: (lambda x: x * x * (3 - 2 * x))(min(1, (n + 1) / fps / .3)); y = lambda g, on: f"lutyuv=y='clip(16+(val-16)*{g:.4f},16,235)':enable='{on}'"; hold = lambda n: f'trim=start_frame={n},setpts=PTS-STARTPTS,loop=loop={n}:size=1:start=0,setpts=N/{fps}/TB'
    return f"split[a][b];[a]{hold(3)},{y(1 / s(3), 'lt(n,4)')},{y(1 / s(4), 'eq(n,4)')},{y(1 / s(5), 'eq(n,5)')}[y];[b]{hold(6)}[c];[y][c]mergeplanes=0x001112:yuv420p"  # light from the frame itself, colour from the first full one: too little of it is left in the dark
if __name__ == '__main__':
    v = light(sys.argv[1]); print(sys.argv[1], 'light given back' if v else 'opens bright')
    if v: subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', sys.argv[1], '-map', '0:v:0', '-vf', v, '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', sys.argv[2]], check=True)
