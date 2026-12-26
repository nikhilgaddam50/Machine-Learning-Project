
from setuptools import find_packages, setup
from typing import List

hyhen_e_dot = '-e .'


def get_requirements(file_path: str) -> List[str]:
    '''
    This function will return a list of requirements.
    '''

    requirements = []

    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n", "") for req in requirements]

        if hyhen_e_dot in requirements:
            requirements.remove(hyhen_e_dot)

    return requirements


setup(
    name='ml project',
    version='0.0.1',
    author='nikhil',
    author_email='nikhilgaddam50@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)
