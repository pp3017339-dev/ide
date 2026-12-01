import sys
import os
import subprocess
import tempfile

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPlainTextEdit,
    QFileDialog,
    QSplitter,
)
from PySide6.QtGui import QFont, QAction, QKeySequence
from PySide6.QtCore import Qt


class CodeEditor(QPlainTextEdit):
    def __init__(self):
        super().__init__()
        font = QFont("Consolas", 12)
        self.setFont(font)
        self.setTabStopDistance(
            4 * self.fontMetrics().horizontalAdvance(" ")
        )


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My C++ Code Editor")
        self.resize(900, 700)

        self.file_path = None

        self.editor = CodeEditor()

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 11))
        self.output.setPlaceholderText(
            "Compilation and program output will appear here..."
        )

        splitter = QSplitter(Qt.Vertical)
        splitter.addWidget(self.editor)
        splitter.addWidget(self.output)
        splitter.setSizes([480, 220])

        self.setCentralWidget(splitter)

        self.make_menus()

    def make_menus(self):

        file_menu = self.menuBar().addMenu("File")

        open_action = QAction("Open", self)
        open_action.setShortcut(QKeySequence("Ctrl+O"))
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        save_action = QAction("Save", self)
        save_action.setShortcut(QKeySequence("Ctrl+S"))
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)

        save_as_action = QAction("Save As", self)
        save_as_action.setShortcut(QKeySequence("Ctrl+Shift+S"))
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)

        run_menu = self.menuBar().addMenu("Run")

        run_action = QAction("Compile and Run", self)
        run_action.setShortcut(QKeySequence("F5"))
        run_action.triggered.connect(self.run_code)
        run_menu.addAction(run_action)

    def open_file(self):

        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open C++ file",
            "",
            "C++ files (*.cpp *.cc *.cxx);;All files (*)"
        )

        if path:
            with open(path, "r", encoding="utf-8") as f:
                self.editor.setPlainText(f.read())

            self.file_path = path
            self.setWindowTitle(
                f"My C++ Code Editor - {path}"
            )

    def save_file(self):

        if not self.file_path:
            return self.save_file_as()

        try:
            with open(self.file_path, "w", encoding="utf-8") as f:
                f.write(self.editor.toPlainText())

            return True

        except OSError as e:
            self.output.setPlainText(str(e))
            return False

    def save_file_as(self):

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save C++ file",
            "",
            "C++ files (*.cpp);;All files (*)"
        )

        if not path:
            return False

        if not os.path.splitext(path)[1]:
            path += ".cpp"

        self.file_path = path

        self.setWindowTitle(
            f"My C++ Code Editor - {path}"
        )

        return self.save_file()

    def run_code(self):

        if not self.save_file():
            return

        self.output.setPlainText("Compiling C++ program...\n")
        QApplication.processEvents()

        exe_path = os.path.splitext(self.file_path)[0]

        try:
            # Compile C++ program
            compile_result = subprocess.run(
                [
                    "g++",
                    "-std=c++17",
                    self.file_path,
                    "-o",
                    exe_path
                ],
                capture_output=True,
                text=True,
                timeout=30
            )

            if compile_result.returncode != 0:
                self.output.setPlainText(
                    "Compilation failed!\n\n"
                    + compile_result.stderr
                )
                return

            self.output.setPlainText(
                "Compilation successful!\n\nRunning program...\n\n"
            )

            QApplication.processEvents()

            # Execute compiled C++ program
            run_result = subprocess.run(
                [exe_path],
                capture_output=True,
                text=True,
                timeout=30
            )

            self.output.setPlainText(
                "Compilation successful!\n\n"
                "Program Output:\n"
                + run_result.stdout
                + run_result.stderr
            )

        except FileNotFoundError:
            self.output.setPlainText(
                "Error: g++ compiler not found!\n"
                "Please install GCC/G++ and add it to PATH."
            )

        except subprocess.TimeoutExpired:
            self.output.setPlainText(
                "Stopped: program ran longer than 30 seconds."
            )

        except OSError as e:
            self.output.setPlainText(
                "Execution error:\n" + str(e)
            )


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())