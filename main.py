from js import document

def generate_message():
    output_div = document.getElementById("output")
    output_div.innerText = ""

    name = document.getElementById("name").value.strip()
    age = document.getElementById("age").value.strip()
    school = document.getElementById("school").value.strip()

    greeting = "Hello, \"Student\"!"
    tab_space = "\t"

    message = f"""
{greeting}

Student Profile:
Name:{tab_space}{name}
Age:{tab_space}{age}
School:{tab_space}{school}

Thanks for using our student profile generator!\\
"""
    output_div.innerText = message




