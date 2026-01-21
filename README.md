# 🧲 3D Magnetic Force Simulator

An interactive 3D visualization of magnetic dipole forces, built with Three.js.

![demo](https://img.shields.io/badge/demo-live-brightgreen)
![license](https://img.shields.io/badge/license-MIT-blue)

## ✨ Features

- **3D Interactive Visualization**: Real-time magnetic force simulation
- **Bar Magnet Model**: N-pole (red) / S-pole (white) visualization
- **Force Vector Display**: Shows the force acting on the test magnet
- **Force Field Grid**: Visualize attraction (blue) / repulsion (red) patterns
- **Adjustable Parameters**:
  - Test magnet position (X, Y, Z)
  - Test magnet orientation (θ, φ)
  - Camera FOV (field of view)
- **Camera Controls**: Rotate, zoom, and pan

## 🚀 Quick Start

### Local

Simply open `app/index.html` in your browser:

```bash
open app/index.html
```

### Docker (for Cloud Run)

```bash
docker build -t magnetic-sim .
docker run -p 8080:8080 magnetic-sim
```

Then visit http://localhost:8080

## 🎮 Controls

| Action | Mouse/Key |
|--------|-----------|
| Rotate view | Left-click + drag |
| Zoom | Scroll wheel |
| Pan | Right-click + drag |

## 📐 Physics Model

This simulation uses the **magnetic dipole-dipole interaction** model:

- **Magnetic field**: B(r) = (μ₀/4π) × [3(m·r̂)r̂ - m] / r³
- **Force**: F = ∇(m_test · B)

Where:
- `m`: Magnetic moment vector
- `r`: Position vector from source dipole
- `μ₀`: Permeability of free space

## 🛠️ Tech Stack

- **Three.js**: 3D rendering
- **ES Modules**: Modern JavaScript
- **Pure HTML/CSS/JS**: No build step required

## 📁 Project Structure

```
sim/
├── app/
│   └── index.html    # Main application (single file)
├── src/              # Python simulation scripts
├── config/           # Configuration files
├── Dockerfile        # For Cloud Run deployment
└── README.md
```

## 🌐 Deployment

This app is ready for Cloud Run deployment:

1. Build and push the Docker image
2. Deploy to Cloud Run
3. Access via the provided URL

## 📝 License

MIT License - Feel free to use and modify!

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.
