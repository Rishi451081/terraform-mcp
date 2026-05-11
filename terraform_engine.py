import subprocess

TERRAFORM_DIR = "terraform"

def run_command(command):

    result = subprocess.run(
        command,
        cwd=TERRAFORM_DIR,
        capture_output=True,
        text=True
    )

    return {
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode
    }

def terraform_init():

    return run_command(["terraform", "init"])

def terraform_validate():

    return run_command(["terraform", "validate"])

def terraform_plan():

    return run_command(["terraform", "plan"])

def terraform_apply():

    return run_command([
        "terraform",
        "apply",
        "-auto-approve"
    ])

def terraform_destroy():

    return run_command([
        "terraform",
        "destroy",
        "-auto-approve"
    ])