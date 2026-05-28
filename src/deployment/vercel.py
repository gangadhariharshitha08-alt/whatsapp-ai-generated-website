import subprocess
import re


def deploy_site(site_folder):

    try:

        result = subprocess.run(
            [
                "vercel",
                "--prod",
                "--yes"
            ],
            cwd=site_folder,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            shell=True
        )

        output = (
            result.stdout
            + result.stderr
        )

        print("\nVERCEL OUTPUT:\n")
        print(output)

        match = re.search(
            r"https://.*?vercel.app",
            output
        )

        if match:

            return match.group(0)

        return "Deployment URL not found"

    except Exception as e:

        print("\nERROR:")
        print(str(e))

        return "Deployment Failed"