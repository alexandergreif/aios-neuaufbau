"""Child process entry point for isolated unittest discovery.

The parent invokes this file with -I. The child writes one private JSON report.
"""
import inspect
import json
from pathlib import Path
import sys
import unittest


def main():
    root, start, pattern, report, match = sys.argv[1:]
    root_path = Path(root).resolve()
    sys.path.insert(0, str(root_path))
    data = {"tests_run": 0, "names": [], "failed": [], "messages": [],
            "files": {}, "unmapped": [], "error": ""}

    def test_files(test):
        # Discovery needs the class as well as an inherited, decorated or
        # dynamically attached method. They may come from different files.
        method = getattr(test, test._testMethodName, None)
        for owner in (type(test), method):
            try:
                source = inspect.getsourcefile(inspect.unwrap(owner))
                if source:
                    yield Path(source).resolve().relative_to(root_path).as_posix()
            except (AttributeError, OSError, TypeError, ValueError):
                continue

    def add_file(name, test):
        paths = data["files"].setdefault(name, [])
        observed = list(test_files(test))
        if not observed:
            data["unmapped"].append(name)
        for path in observed:
            if path not in paths:
                paths.append(path)

    class Result(unittest.TestResult):
        def __init__(self):
            super().__init__()
            self.started = set()
            self.skipped_ids = set()

        def startTest(self, test):
            super().startTest(test)
            self.started.add(id(test))

        def addSkip(self, test, reason):
            super().addSkip(test, reason)
            self.skipped_ids.add(id(test))

        def stopTest(self, test):
            name = getattr(test, "_testMethodName", "")
            if id(test) not in self.skipped_ids and not isinstance(test, unittest.loader._FailedTest):
                if name:
                    data["names"].append(name)
                    add_file(name, test)
                    data["tests_run"] += 1
            super().stopTest(test)

        def failure(self, test, err, *, name=None, parent=None):
            parent = parent or test
            name = name or getattr(parent, "_testMethodName", "")
            data["failed"].append(name)
            data["messages"].append(str(err[1]) or type(err[1]).__name__)
            add_file(name, parent)

        def addFailure(self, test, err):
            super().addFailure(test, err)
            self.failure(test, err)

        def addError(self, test, err):
            super().addError(test, err)
            if not isinstance(test, unittest.TestCase) or isinstance(test, unittest.loader._FailedTest):
                data["error"] = "Testentdeckung oder Import fehlgeschlagen"
            else:
                self.failure(test, err)

        def addSubTest(self, test, subtest, err):
            super().addSubTest(test, subtest, err)
            if err is not None:
                self.failure(subtest, err, name=test._testMethodName, parent=test)

        def addUnexpectedSuccess(self, test):
            super().addUnexpectedSuccess(test)
            name = test._testMethodName
            data["failed"].append(name)
            data["messages"].append("Unerwarteter Erfolg")
            add_file(name, test)

    try:
        loader = unittest.TestLoader()
        if match:
            loader.testNamePatterns = ["*" + match + "*"]
        suite = loader.discover(start_dir=start, pattern=pattern)
        planned = suite.countTestCases()
        result = Result()
        suite.run(result)
        if result.shouldStop:
            data["error"] = "Testlauf vorzeitig gestoppt"
        if not data["tests_run"]:
            data["error"] = data["error"] or "Kein Test ausgeführt"
        if result.testsRun != len(result.started) or result.testsRun != planned:
            data["error"] = "Unvollständiger unittest-Lauf"
    except BaseException as exc:
        data["error"] = "Testentdeckung oder Testlauf abgebrochen: " + type(exc).__name__
    Path(report).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return 1 if data["failed"] or data["error"] else 0


if __name__ == "__main__":
    sys.exit(main())
