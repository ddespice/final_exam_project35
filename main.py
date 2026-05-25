from week1 import Week1
from week2 import Week2
from week3 import Week3
from week4 import Week4
from week5 import Week5
from week6 import Week6
from week7 import Week7
from week8 import Week8
from week9 import Week9
from week10 import Week10
from week11 import Week11
from week12 import Week12
from week13 import Week13


def main():
    print("=== Week 1: Data structure ===")
    Week1().run()

    print("\n=== Week 2: Date validation ===")
    Week2().run()

    print("\n=== Week 3: CRUD operations ===")
    Week3().run()

    print("\n=== Week 4: Filter functions ===")
    Week4().run()

    print("\n=== Week 5: LeaveManager (basic) ===")
    Week5().run()

    print("\n=== Week 6: LeaveManager (extended) ===")
    Week6().run()

    print("\n=== Week 7: Generator by team ===")
    Week7().run()

    print("\n=== Week 8: JSON export ===")
    Week8().run()

    print("\n=== Week 9: Pandas — duration stats ===")
    Week9().run()

    print("\n=== Week 10: Pandas — groupby employee ===")
    Week10().run()

    print("\n=== Week 11: Pandas — groupby team ===")
    Week11().run()

    print("\n=== Week 12: Full report + CSV ===")
    Week12().run()

    print("\n=== Week 13: Chart (leave_load.png) ===")
    Week13().run()

    print("\n=== Week 14: FastAPI ===")
    print("Run `python week14.py` and open http://127.0.0.1:8000/docs")


if __name__ == "__main__":
    main()
