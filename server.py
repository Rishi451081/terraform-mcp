from mcp.server.fastmcp import FastMCP

from generate_tf import generate_terraform
from terraform_engine import *

mcp = FastMCP("Terraform-MCP")

# =====================================
# CREATE INFRA
# =====================================

@mcp.tool()
def create_infrastructure(prompt: str):

    """
    Generate and deploy Terraform infrastructure
    """

    tf_code = generate_terraform(prompt)

    with open("terraform/main.tf", "w") as f:
        f.write(tf_code)

    init_result = terraform_init()

    validate_result = terraform_validate()

    if validate_result["returncode"] != 0:

        return {
            "status": "validation_failed",
            "error": validate_result
        }

    plan_result = terraform_plan()

    apply_result = terraform_apply()

    return {
        "status": "success",
        "terraform_code": tf_code,
        "plan": plan_result,
        "apply": apply_result
    }

# =====================================
# PLAN ONLY
# =====================================

@mcp.tool()
def plan_infrastructure():

    """
    Run terraform plan
    """

    return terraform_plan()

# =====================================
# DESTROY INFRA
# =====================================

@mcp.tool()
def destroy_infrastructure():

    """
    Destroy Terraform infrastructure
    """

    return terraform_destroy()

# =====================================
# VALIDATE INFRA
# =====================================

@mcp.tool()
def validate_infrastructure():

    """
    Validate Terraform code
    """

    return terraform_validate()

# if __name__ == "__main__":

#     mcp.run()

if __name__ == "__main__":

    action = input("Enter action (create/destroy): ")

    if action == "create":

        result = create_infrastructure(
            input("Enter infra prompt: ")
        )

    elif action == "destroy":

        result = destroy_infrastructure()

    print(result)