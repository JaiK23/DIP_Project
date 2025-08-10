import os
import subprocess

def list_scripts(folder):
    """
    List all Python scripts in the given folde1r.
    """
    scripts = [f for f in os.listdir(folder) if f.endswith('.py') and f != os.path.basename(__file__)]
    return scripts

def execute_script(script_path):
    """
    Execute the given Python script using subprocess.
    """
    try:
        subprocess.run(['python', script_path], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error: Script {script_path} exited with error code {e.returncode}.")
    except FileNotFoundError:
        print("Error: Python interpreter not found.")

def main():
    print("************************Digital Image Processing Project**************")
    print("\nSubject Code : 21CS3023\n")
    print("Topic : Application of Bit plane Slicing and using some filters\n")
    print("Team members : Kartik(211), Jai Kishan(023), Ashutosh(018)\n")           
    print("**********************************************************************")
    # Define the folder containing scripts
    folder = os.getcwd()  # Use the current working directory
    print(f"Scripts directory: {folder}\n")

    # List available scripts
    scripts = list_scripts(folder)
    if not scripts:
        print("No Python scripts found in the directory.")
        return

    print("Available Python scripts:")
    for idx, script in enumerate(scripts, start=1):
        print(f"{idx}. {script}")

    # Get user choice

    try:
        choice = int(input("\nEnter the number of the script you want to run (any letter to exit, 9 for restart): "))
        if choice == 0:
            print("Exiting.")

        if choice == 9:
             print("Restarted...\n")
             return main()
        if 1 <= choice <= len(scripts):
            selected_script = scripts[choice - 1]
            print(f"Running script: {selected_script}\n")
            execute_script(os.path.join(folder, selected_script))
            return main()
        else:
            print("Invalid choice. Please select a valid script number.")
            return main()
    except ValueError:
        print("Invalid input. Please enter a valid number...Exiting now")

if __name__ == "__main__":
    main()
