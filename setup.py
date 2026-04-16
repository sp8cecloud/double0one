from setuptools import  setup, find_packages

setup(
    name='mypackage',
    version='0.1',
    packages=find_packages(exclude=['tests*']),
    licence='MIT',
    description='A package that contains a function to return the top n items from a list in descending order',
    long_description=open('README.md').read(), 
    install_requires=['numpy'],
    url='https://github.com/sp8cecloud/mypackage',
    author='Paul V. Inima',
    author_email='paulvugasu@gmail.com'
)