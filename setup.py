"""Setup configuration for Hunter.io API client."""

from pathlib import Path
from setuptools import setup, find_packages

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / 'README.md').read_text()

setup(
    name='hunter-client',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A Python client for Hunter.io API',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/hunter-client',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    python_requires='>=3.10',
    install_requires=[
        'requests>=2.31.0',
        'pydantic>=2.5.0',
        'typing-extensions>=4.9.0',
    ],
    extras_require={
        'dev': [
            'mypy>=1.8.0',
            'wemake-python-styleguide==0.19.2',
            'pytest>=7.4.0',
            'pytest-cov>=4.1.0',
            'pytest-mock>=3.12.0',
            'types-requests>=2.31.0',
        ],
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
    ],
)
