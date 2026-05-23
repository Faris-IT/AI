# optimasi.py - File terpisah (opsional)
import os
import multiprocessing

def setup_optimal_config():
    cpu_count = multiprocessing.cpu_count()
    optimal_threads = max(1, cpu_count // 2)
    
    os.environ["OMP_NUM_THREADS"] = str(optimal_threads)
    os.environ["OPENBLAS_NUM_THREADS"] = str(optimal_threads)
    os.environ["OPENBLAS_CORETYPE"] = "RYZEN"
    os.environ["FLAGS_use_mkldnn"] = "1"
    
    print(f"✅ AMD CPU Optimized: {optimal_threads} threads")
    return optimal_threads

if __name__ == "__main__":
    setup_optimal_config()