note = "this is just a helper, it wont display every single command. (and dont run del /s /q / or format unless you know what you're doing.)"
print(note + "\n")
cmd = input("Would you like to run the program? (y/n): ")
if cmd == "y":
    def run_program():
        while True:
            choices = [
                "dir",
                "dir /w",
                "dir /a",
                "cd",
                "mkdir",
                "rmdir",
                "type",
                "copy",
                "move",
                "del",
                "erase",
                "echo",
                "cls",
                "doskey /history",
                "whoami",
                "hostname",
                "date",
                "time",
                "systeminfo",
                "driverquery",
                "ver",
                "wmic",
                "diskpart",
                "chkdsk",
                "fsutil",
                "tasklist",
                "taskkill",
                "ipconfig",
                "ping",
                "curl",
                "wget",
                "ssh",
                "scp",
                "tar",
                "expand",
                "where",
                "help",
                "assoc",
                "attrib",
                "icacls",
                "diskpart",
                "mountvol",
                "runas",
                "winget",
                "winget update",
                "winget upgrade",
                "notepad",
            ]
            ask_cmd = input("What command would you want me to explain heh (e.g., 'dir', 'cd', 'echo Hello'): ").lower().strip()
            if ask_cmd not in choices:
                print("Invalid command. Please choose from the available commands.")
                continue
            cmd_desc = {
                "dir": "List directory contents",
                "dir /w": "List directory contents in wide format",
                "dir /a": "List all files and directories, including hidden and system files",
                "cd": "Change directory or display the current directory",
                "mkdir": "Create a new directory",
                "rmdir": "Remove a directory",
                "type": "Display text file contents",
                "copy": "Copy one or more files",
                "move": "Move or rename files and directories",
                "del": "Delete one or more files",
                "erase": "Delete one or more files",
                "echo": "Display a message or control command echoing",
                "cls": "Clear the terminal screen",
                "doskey /history": "Display command history",
                "whoami": "Display the current user name",
                "hostname": "Display the system hostname",
                "date": "Display or set the current date",
                "time": "Display or set the current time",
                "systeminfo": "Display detailed system and operating system information",
                "driverquery": "Display installed device drivers",
                "ver": "Display the Windows version",
                "wmic": "Query and manage Windows information",
                "diskpart": "Manage disks, partitions, volumes, and virtual disks",
                "chkdsk": "Check a disk and display or repair its status",
                "fsutil": "Perform file system administration tasks",
                "tasklist": "Display running processes",
                "taskkill": "Stop a running process",
                "ipconfig": "Display IP configuration",
                "ping": "Test network connectivity",
                "curl": "Transfer data from or to a server",
                "wget": "Download files from the web in PowerShell",
                "ssh": "Connect to a remote server via SSH",
                "scp": "Securely copy files between hosts",
                "tar": "Create or extract archive files",
                "expand": "Extract files from a Windows cabinet archive",
                "where": "Locate a command or executable",
                "help": "Display command help",
                "assoc": "Display or modify file extension associations",
                "attrib": "Display or change file attributes",
                "icacls": "Display or modify file and folder permissions",
                "mountvol": "Create, delete, or list volume mount points",
                "runas": "Run a program as another user",
                "winget": "Interact with the Windows Package Manager",
                "winget update": "Check for package updates",
                "winget upgrade": "Upgrade installed packages",
                "notepad": "Open a text file in Notepad",
            }
            print(cmd_desc[ask_cmd])
            break

    run_program()
    while True:
        try_again = input("Would you like to run another command? (y/n): ").lower().strip()
        if try_again == "n":
            break
        run_program()
