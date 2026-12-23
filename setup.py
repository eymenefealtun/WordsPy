from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    description = f.read()

VERSION = '2.1.0'
DESCRIPTION = 'Get words for any language.'
LONG_DESCRIPTION =description

# Setting up
setup(
    name="WordsPy",
    version=VERSION,
    author="eymenefealtun (Eymen Efe Altun)",
    author_email="<eymenefealtun@hotmail.com>",
    description=DESCRIPTION,
    long_description_content_type="text/markdown",
    long_description=LONG_DESCRIPTION,
    url="https://github.com/eymenefealtun/WordsPy",
    project_urls={
        "Word lists": "https://github.com/eymenefealtun/all-words-in-all-languages",
    },
    license="Apache-2.0",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=['requests'],
    keywords=['python', 'words', 'extraction', 'word', 'lexicon'],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Operating System :: Unix",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: Microsoft :: Windows",
    ]
)
