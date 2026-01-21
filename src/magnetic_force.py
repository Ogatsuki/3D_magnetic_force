#!/usr/bin/env python3
"""
磁気双極子間の力シミュレーション

中心磁石（z軸方向）の周りにテスト磁石を配置したとき、
テスト磁石に働く力を計算・可視化する。

物理:
- 磁気双極子が作る磁場: B(r) = (μ₀/4π) * [3(m·r̂)r̂ - m] / r³
- テスト磁石に働く力: F = ∇(m₂·B)
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import yaml
from pathlib import Path


# =============================================================================
# 物理計算
# =============================================================================

def dipole_field(r: np.ndarray, m: np.ndarray, mu0_4pi: float = 1e-7) -> np.ndarray:
    """
    磁気双極子が作る磁場を計算
    
    Parameters:
        r: 位置ベクトル (3,) or (N, 3)
        m: 磁気モーメントベクトル (3,)
        mu0_4pi: μ₀/(4π) [T·m/A]
    
    Returns:
        B: 磁場ベクトル (3,) or (N, 3)
    """
    r = np.atleast_2d(r)
    r_norm = np.linalg.norm(r, axis=1, keepdims=True)
    
    # 原点近傍は無限大になるため避ける
    r_norm = np.maximum(r_norm, 1e-10)
    
    r_hat = r / r_norm
    m_dot_r = np.sum(m * r_hat, axis=1, keepdims=True)
    
    B = mu0_4pi * (3 * m_dot_r * r_hat - m) / (r_norm ** 3)
    
    return B.squeeze()


def force_on_dipole(r_test: np.ndarray, m_test: np.ndarray, 
                    m_main: np.ndarray, mu0_4pi: float = 1e-7,
                    delta: float = 1e-6) -> np.ndarray:
    """
    テスト磁石に働く力を数値勾配で計算
    
    F = ∇(m_test · B(r))
    
    Parameters:
        r_test: テスト磁石の位置 (3,)
        m_test: テスト磁石の磁気モーメント (3,)
        m_main: 中心磁石の磁気モーメント (3,)
        mu0_4pi: μ₀/(4π)
        delta: 数値微分の刻み幅
    
    Returns:
        F: 力ベクトル (3,)
    """
    F = np.zeros(3)
    
    for i in range(3):
        # 前進差分
        r_plus = r_test.copy()
        r_plus[i] += delta
        B_plus = dipole_field(r_plus, m_main, mu0_4pi)
        U_plus = np.dot(m_test, B_plus)
        
        # 後退差分
        r_minus = r_test.copy()
        r_minus[i] -= delta
        B_minus = dipole_field(r_minus, m_main, mu0_4pi)
        U_minus = np.dot(m_test, B_minus)
        
        # 中心差分
        F[i] = (U_plus - U_minus) / (2 * delta)
    
    return F


def compute_force_field(grid_range: float, n_points: int,
                        m_main: np.ndarray, m_test: np.ndarray,
                        mu0_4pi: float = 1e-7) -> tuple:
    """
    3次元グリッド上で力場を計算
    
    Parameters:
        grid_range: グリッド範囲 (-range ~ +range)
        n_points: 各軸の点数
        m_main: 中心磁石の磁気モーメント
        m_test: テスト磁石の磁気モーメント（向き）
        mu0_4pi: μ₀/(4π)
    
    Returns:
        X, Y, Z: メッシュグリッド
        Fx, Fy, Fz: 力の成分
    """
    coords = np.linspace(-grid_range, grid_range, n_points)
    X, Y, Z = np.meshgrid(coords, coords, coords, indexing='ij')
    
    Fx = np.zeros_like(X)
    Fy = np.zeros_like(Y)
    Fz = np.zeros_like(Z)
    
    for i in range(n_points):
        for j in range(n_points):
            for k in range(n_points):
                r = np.array([X[i,j,k], Y[i,j,k], Z[i,j,k]])
                
                # 原点近傍はスキップ
                if np.linalg.norm(r) < grid_range * 0.1:
                    continue
                
                F = force_on_dipole(r, m_test, m_main, mu0_4pi)
                Fx[i,j,k] = F[0]
                Fy[i,j,k] = F[1]
                Fz[i,j,k] = F[2]
    
    return X, Y, Z, Fx, Fy, Fz


# =============================================================================
# 可視化
# =============================================================================

def plot_force_field_3d(X, Y, Z, Fx, Fy, Fz, 
                        arrow_scale: float = 0.1,
                        figsize: tuple = (10, 8),
                        output_path: Path = None):
    """
    3D力場をベクトル場として可視化
    """
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection='3d')
    
    # 力の大きさで色付け
    F_magnitude = np.sqrt(Fx**2 + Fy**2 + Fz**2)
    F_magnitude_normalized = F_magnitude / (F_magnitude.max() + 1e-10)
    
    # 原点近傍を除外してプロット
    mask = F_magnitude > 0
    
    ax.quiver(X[mask], Y[mask], Z[mask],
              Fx[mask], Fy[mask], Fz[mask],
              length=arrow_scale,
              normalize=True,
              color=plt.cm.coolwarm(F_magnitude_normalized[mask]),
              arrow_length_ratio=0.3)
    
    # 中心磁石を表示
    ax.scatter([0], [0], [0], color='red', s=200, marker='o', label='Main Magnet')
    ax.quiver([0], [0], [0], [0], [0], [0.3], color='red', arrow_length_ratio=0.3)
    
    ax.set_xlabel('X [m]')
    ax.set_ylabel('Y [m]')
    ax.set_zlabel('Z [m]')
    ax.set_title('Magnetic Force on Test Dipole\n(Main magnet: z-direction at origin)')
    ax.legend()
    
    # ビューアングル設定
    ax.view_init(elev=20, azim=45)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        print(f"Saved: {output_path}")
    
    plt.close()
    return fig


def plot_force_slices(X, Y, Z, Fx, Fy, Fz,
                      figsize: tuple = (15, 5),
                      output_path: Path = None):
    """
    XY, XZ, YZ平面での力場スライスを可視化
    """
    n = X.shape[0]
    mid = n // 2
    
    fig, axes = plt.subplots(1, 3, figsize=figsize)
    
    # XY平面 (z=0)
    ax = axes[0]
    ax.quiver(X[:,:,mid], Y[:,:,mid], Fx[:,:,mid], Fy[:,:,mid],
              color='blue', scale=None)
    ax.scatter([0], [0], color='red', s=100, zorder=5)
    ax.set_xlabel('X [m]')
    ax.set_ylabel('Y [m]')
    ax.set_title('XY Plane (z=0)')
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    
    # XZ平面 (y=0)
    ax = axes[1]
    ax.quiver(X[:,mid,:], Z[:,mid,:], Fx[:,mid,:], Fz[:,mid,:],
              color='green', scale=None)
    ax.scatter([0], [0], color='red', s=100, zorder=5)
    ax.set_xlabel('X [m]')
    ax.set_ylabel('Z [m]')
    ax.set_title('XZ Plane (y=0)')
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    
    # YZ平面 (x=0)
    ax = axes[2]
    ax.quiver(Y[mid,:,:], Z[mid,:,:], Fy[mid,:,:], Fz[mid,:,:],
              color='purple', scale=None)
    ax.scatter([0], [0], color='red', s=100, zorder=5)
    ax.set_xlabel('Y [m]')
    ax.set_ylabel('Z [m]')
    ax.set_title('YZ Plane (x=0)')
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    
    plt.suptitle('Force Field Slices (Test magnet: z-direction)', y=1.02)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        print(f"Saved: {output_path}")
    
    plt.close()
    return fig


# =============================================================================
# メイン
# =============================================================================

def load_config(config_path: Path) -> dict:
    """パラメータ設定を読み込む"""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def main():
    # パス設定
    script_dir = Path(__file__).parent
    project_dir = script_dir.parent
    config_path = project_dir / 'config' / 'params.yaml'
    figures_dir = project_dir / 'results' / 'figures'
    data_dir = project_dir / 'results' / 'data'
    
    # 設定読み込み
    config = load_config(config_path)
    
    # パラメータ抽出
    m_main = np.array(config['main_magnet']['moment']) * config['main_magnet']['strength']
    m_test = np.array(config['test_magnet']['moment']) * config['test_magnet']['strength']
    mu0_4pi = config['physics']['mu0_over_4pi']
    
    grid_range = config['visualization']['grid_range']
    n_points = config['visualization']['grid_points']
    arrow_scale = config['visualization']['arrow_scale']
    figsize = tuple(config['visualization']['figure_size'])
    
    print("=" * 60)
    print("磁気双極子間の力シミュレーション")
    print("=" * 60)
    print(f"中心磁石 (メイン): {m_main}")
    print(f"テスト磁石: {m_test}")
    print(f"グリッド範囲: ±{grid_range} m, {n_points}点/軸")
    print()
    
    # 力場計算
    print("力場を計算中...")
    X, Y, Z, Fx, Fy, Fz = compute_force_field(
        grid_range, n_points, m_main, m_test, mu0_4pi
    )
    print("計算完了!")
    print()
    
    # 統計情報
    F_mag = np.sqrt(Fx**2 + Fy**2 + Fz**2)
    F_nonzero = F_mag[F_mag > 0]
    if len(F_nonzero) > 0:
        print(f"力の大きさ: min={F_nonzero.min():.2e}, max={F_nonzero.max():.2e} N")
    
    # 可視化
    print("\n可視化を生成中...")
    
    # 3Dプロット
    plot_force_field_3d(
        X, Y, Z, Fx, Fy, Fz,
        arrow_scale=arrow_scale,
        figsize=figsize,
        output_path=figures_dir / 'force_field_3d.png'
    )
    
    # スライスプロット
    plot_force_slices(
        X, Y, Z, Fx, Fy, Fz,
        figsize=(15, 5),
        output_path=figures_dir / 'force_field_slices.png'
    )
    
    # データ保存
    np.savez(
        data_dir / 'force_field.npz',
        X=X, Y=Y, Z=Z, Fx=Fx, Fy=Fy, Fz=Fz,
        m_main=m_main, m_test=m_test
    )
    print(f"Saved: {data_dir / 'force_field.npz'}")
    
    print("\n完了!")
    print(f"結果: {figures_dir}")


if __name__ == '__main__':
    main()
