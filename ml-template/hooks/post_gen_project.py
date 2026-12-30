import shutil

if "{{ cookiecutter.pakai_notebook }}" == "False":
    shutil.rmtree("notebooks")