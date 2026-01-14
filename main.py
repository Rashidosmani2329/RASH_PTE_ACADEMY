import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QStackedWidget, QMessageBox, QPushButton

from core.database import Database
from ui.login import LoginPage
from ui.mock_runner import MockRunnerPage
from ui.report import ReportPage

APP_NAME = "RASH PTE ACADEMY"

class HomePage(QWidget):
    def __init__(self, db, go_runner):
        super().__init__()
        self.db = db
        self.go_runner = go_runner
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24,24,24,24)
        layout.setSpacing(12)
        btn = QPushButton("Start FULL MOCK (S10 W10 R10 L10)")
        btn.setFixedHeight(44)
        btn.clicked.connect(lambda: self.go_runner({"speaking":10,"writing":10,"reading":10,"listening":10}))
        layout.addWidget(btn)
        layout.addStretch(1)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.db = Database("app.db")

        self.stack = QStackedWidget()
        self.report = ReportPage()
        self.runner = MockRunnerPage(self.db, self.on_finish_report)
        self.home = HomePage(self.db, self.start_mock)

        self.login = LoginPage(self.db, self.on_logged_in)

        self.stack.addWidget(self.login)   # 0
        self.stack.addWidget(self.home)    # 1
        self.stack.addWidget(self.runner)  # 2
        self.stack.addWidget(self.report)  # 3

        root = QVBoxLayout(self)
        root.addWidget(self.stack)
        self.stack.setCurrentWidget(self.login)

    def on_logged_in(self, user_row):
        QMessageBox.information(self, "Login", f"Welcome {user_row['name']} ({user_row['role']})")
        self.stack.setCurrentWidget(self.home)

    def start_mock(self, plan):
        if self.db.count_questions() == 0:
            QMessageBox.warning(self, "No Questions", "Import questions first: python tools/import_questions.py")
            return
        self.stack.setCurrentWidget(self.runner)
        self.runner.start_full(plan)

    def on_finish_report(self, report):
        self.report.set_report(report)
        self.stack.setCurrentWidget(self.report)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.showMaximized()
    sys.exit(app.exec())
