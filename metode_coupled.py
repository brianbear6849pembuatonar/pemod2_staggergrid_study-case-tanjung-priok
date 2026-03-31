import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter

# parameter domain
P_input = float(input("Masukkan Panjang Kanal (meter) : "))
Jam_input = float(input("Masukkan Lama Simulasi (jam) : "))
d = 10.0            
dx = 10.0           
g = 9.81
dt = 0.5            
Nx = int(P_input / dx) + 1
x_axis = np.arange(0, Nx) * dx
A = 0.26 
T_pasut = 24 * 3600            
sigma = (2 * np.pi) / T_pasut

# pengaturan frame
steps_per_frame = 600 
waktu_per_frame = steps_per_frame * dt 
total_frames = int((Jam_input * 3600) / waktu_per_frame)

# inisiasi nilai awal
zeta = np.zeros(Nx) 
u = np.zeros(Nx)    

fig, ax = plt.subplots(figsize=(10, 6))
line_zeta, = ax.plot(x_axis, zeta, 'b-', linewidth=2, label='Elevasi (m)')
line_u, = ax.plot(x_axis, u, 'r-', linewidth=1.5, label='Kecepatan (m/s)')

ax.set_xlim(0, P_input)
ax.set_ylim(-1.5, 1.5) 
ax.set_xlabel('Jarak sepanjang kanal (m)')
ax.set_ylabel('Elevasi (m) & Kecepatan (m/s)')
ax.legend(loc='upper right')
ax.grid(True, linestyle='--', alpha=0.5)

ax.set_title("Tanjung Priok - t = 0.00 jam", fontsize=12)
#Perhitungan staggered grid
def update(frame):
    global zeta, u
    
    for _ in range(steps_per_frame):
        t_curr = (frame * steps_per_frame + _) * dt
        
        # Update elevasi (zeta)
        zeta_baru = np.copy(zeta)
        for i in range(1, Nx-1):
            zeta_baru[i] = zeta[i] - (dt / dx) * d * (u[i] - u[i-1])
        
        zeta_baru[0] = 0
        zeta_baru[1] = A * np.cos(sigma * t_curr)
        zeta_baru[Nx-1] = zeta_baru[Nx-2]
        zeta = zeta_baru

        #update U
        u_baru = np.copy(u)
        for i in range(1, Nx-1): 
            u_baru[i] = u[i] - (dt / dx) * g * (zeta[i+1] - zeta[i])
        
        u_baru[0] = 0 
        u_baru[Nx-1] = 0 
        u = u_baru

    line_zeta.set_ydata(zeta)
    line_u.set_ydata(u)
    
    t_jam = (frame * steps_per_frame * dt) / 3600
    ax.set_title(f"Simulasi Kanal P={P_input}m - t = {t_jam:.2f} jam", fontsize=12)
    
    return line_zeta, line_u

ani = FuncAnimation(fig, update, frames=total_frames, interval=33, blit=False, repeat=False)

# untuk mp4
print("lagi loading")
writer = FFMpegWriter(fps=30, metadata=dict(artist='Bennaya'), bitrate=1800)
nama_file = f"Simulasi_Kanal_{int(P_input)}m.mp4"
ani.save(nama_file, writer=writer)

print(f"video telah download '{nama_file}'")
