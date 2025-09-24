import argparse
import os
import glob
import time
from sokoban.map import Map
from sokoban.gif import create_gif, save_images
from search_methods.lrta_star import LRTA_Star
from search_methods.simulated_annealing import SimulatedAnnealing

def clean_images():
    for file_path in glob.glob(os.path.join("images", '*.png')):
        os.remove(file_path)

def run_algorithm(algorithm_class, test_files, output_folder, **kwargs):
    results = []
    for test_file in test_files:
        clean_images()
        name_file = os.path.basename(test_file).split('.')[0]
        print(f"\nRunning {algorithm_class.__name__} on {name_file}")

        map = Map.from_yaml(test_file)
        algorithm = algorithm_class(map, **kwargs)

        start_time = time.time()
        solution = algorithm.solve()
        print(len(solution) - 1)
        end_time = time.time()

        save_images(solution, 'images')
        create_gif('images', name_file, output_folder)

        results.append((name_file, len(solution) - 1, end_time - start_time))

    return results

# python main.py lrta* all
# python main.py simulated-annealing all
# python main.py lrta* easy_map1.yaml
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Sokoban Solver")
    parser.add_argument("algorithm", choices=["lrta*", "simulated-annealing"])
    parser.add_argument("input_file")
    parser.add_argument("--output_folder", default="output_gifs")
    args = parser.parse_args()

    if args.algorithm == "lrta*":
        algorithm = LRTA_Star
    elif args.algorithm == "simulated-annealing":
        algorithm = SimulatedAnnealing
    else:
        raise ValueError("Algoritm necunoscut!")

    if args.input_file == "all":
        test_files = glob.glob(os.path.join("tests", "*.yaml"))
    else:
        test_files = [os.path.join("tests", args.input_file)]

    results = run_algorithm(algorithm, test_files, args.output_folder)

    print("\nSummary:")
    for name_file, steps, execution_time in results:
        print(f"Test file: {name_file}")
        print(f"Steps: {steps}")
        print(f"Execution time: {execution_time:.2f} seconds\n")