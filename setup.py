from setuptools import find_packages, setup 
from typing import List


HYPEN_E_DOT = '-e .'
def get_requirements(file_path:str)->List[str]:
    '''
    this function will return tghe list of requirements
    '''
    requirements=[]
    with open(file_path) as file_obj:
        requirerements=file_obj.readlines()
        requirerements= [req.replace("\n"," ") for req in requirerements]

        if HYPEN_E_DOT in requirements:
            requirerements.remove(HYPEN_E_DOT)


    return requirements



setup(
    name="mlproject",
    version="0.0.1",
    author="Gaural Makwana",
    author_email="makgaural193@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')

)
