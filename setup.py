import setuptools

with open("README.md", "r") as readme:
    long_description = readme.read()

setuptools.setup(
    name='opentdbpy',
    version='1.0.2',
    author='Alanexei',
    description='An API wrapper for interacting with the OpenTDB API.',
    long_description=long_description,
    long_description_content_type="text/markdown",
    url='https://github.com/CobyPowers/OpenTDBpy',
    packages=setuptools.find_packages(),
    install_requires=[
        'requests',
        'requests_cache'
    ],
    keywords=['opentdb', 'api', 'trivia'],
    classifiers=[]
)
