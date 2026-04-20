# Mini-Shell-application-Linux-simular-
Developed as part of the System Programming course at Mersin University, this project is a Mini Shell application that simulates Linux/Bash shell logic in a Windows environment. It demonstrates core operating system principles such as process management, I/O redirection, and pipeline architecture.
 Features
REPL Loop: Continuous command processing structure until the user executes exit.

Built-in Commands: Management of commands like cd, pwd, and exit that directly affect the shell process.

External Command Simulation: Execution of system tools such as ls, df, whoami, and date as child processes via subprocess.

I/O Redirection: Redirecting output to files using the > operator (Week 6).

Pipeline Support: Inter-process data flow using the | operator.

Robust Error Handling: Maintenance of system stability during invalid commands or signal interrupts (Ctrl+C).

 Installation and Usage
Ensure Python is installed on your system.

Clone the repository: git clone https://github.com/gulsukucuk1/Mini-Shell-application-Linux-simular-

Navigate to the directory: cd MiniShell

Run the application: python gulsushell.py
