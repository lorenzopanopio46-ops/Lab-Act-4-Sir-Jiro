import os
import time
import threading
import multiprocessing

files = [
    "student1.txt",
    "student2.txt",
    "student3.txt",
    "student4.txt",
    "student5.txt"
]

data = {
    "student1.txt": [
        "John,18,85,90,88",
        "Mary,19,92,95,90",
        "Peter,18,70,75,72"
    ],
    "student2.txt": [
        "Anna,19,88,91,85",
        "James,18,95,98,96",
        "Linda,19,80,84,82"
    ],
    "student3.txt": [
        "Robert,18,65,70,68",
        "Sarah,19,90,87,92",
        "Michael,18,85,89,86"
    ],
    "student4.txt": [
        "David,19,78,82,80",
        "Jessica,18,94,91,96",
        "Daniel,19,83,85,87"
    ],
    "student5.txt": [
        "Sophia,18,89,93,91",
        "William,19,75,78,80",
        "Emily,18,96,94,98"
    ]
}


def create_files():
    for filename, students in data.items():
        with open(filename, "w") as file:
            for student in students:
                file.write(student + "\n")


def analyze_file(filename):
    grades = []
    students = 0
    passed = 0
    failed = 0

    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split(",")
            student_grades = list(map(int, parts[2:]))

            students += 1
            grades.extend(student_grades)

            average = sum(student_grades) / len(student_grades)

            if average >= 75:
                passed += 1
            else:
                failed += 1

    return students, grades, passed, failed


def get_results(results):
    students = sum(result[0] for result in results)

    grades = []
    for result in results:
        grades.extend(result[1])

    passed = sum(result[2] for result in results)
    failed = sum(result[3] for result in results)

    return (
        students,
        sum(grades) / len(grades),
        max(grades),
        min(grades),
        passed,
        failed
    )


def sequential():
    print("Sequential Processing")
    print("---------------------")

    start = time.time()
    results = []

    for filename in files:
        print(f"Processing {filename}...")
        results.append(analyze_file(filename))

    final = get_results(results)
    end = time.time()

    print()
    print(f"Total Students : {final[0]}")
    print(f"Overall Average : {final[1]:.2f}")
    print(f"Highest Grade   : {final[2]}")
    print(f"Lowest Grade    : {final[3]}")
    print(f"Passed          : {final[4]}")
    print(f"Failed          : {final[5]}")
    print()
    print(f"Execution Time : {end - start:.2f} seconds")

    return final, end - start


thread_results = []


def thread_function(filename):
    result = analyze_file(filename)
    thread_results.append(result)
    print(f"{threading.current_thread().name} processing {filename}")


def multithreading():
    global thread_results
    thread_results = []


    start = time.time()
    threads = []

    for i, filename in enumerate(files, 1):
        thread = threading.Thread(
            target=thread_function,
            args=(filename,),
            name=f"Thread-{i}"
        )
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end = time.time()

    print()
    print(f"Threads Used   : {len(threads)}")
    print(f"Execution Time : {end - start:.2f} seconds")

    return get_results(thread_results), end - start


def process_function(filename):
    result = analyze_file(filename)
    print(f"PID {os.getpid()} processing {filename}")
    return result


def multiprocessing_version():

    start = time.time()

    with multiprocessing.Pool(processes=5) as pool:
        results = pool.map(process_function, files)

    end = time.time()

    print()
    print(f"Threads Used   : 5")
    print(f"Execution Time : {end - start:.2f} seconds")

    return get_results(results), end - start


if __name__ == "__main__":
    create_files()

    print("-" * 107)
    print("========================================")
    print("STUDENT RECORD ANALYZER")
    print("========================================")
    print()

    sequential_result, sequential_time = sequential()

    print()
    print("-" * 107)
    print("Multi-threaded Processing")
    print("-------------------------")
    print()

    thread_result, threading_time = multithreading()

    print()
    print()
    print("-" * 107)
    print("Multi-threaded Processing")
    print("-------------------------")
    print()

    process_result, multiprocessing_time = multiprocessing_version()

    print()
    print()
    print("-" * 107)
    print()
    print("========================================")
    print("PERFORMANCE COMPARISON")
    print("========================================")
    print()

    print(f"Sequential       : {sequential_time:.2f} seconds")
    print(f"Multithreading   : {threading_time:.2f} seconds")
    print(f"Multiprocessing  : {multiprocessing_time:.2f} seconds")
    print()

    times = {
        "Sequential": sequential_time,
        "Multithreading": threading_time,
        "Multiprocessing": multiprocessing_time
    }

    fastest = min(times, key=times.get)

    print(f"Fastest Method   : {fastest}")