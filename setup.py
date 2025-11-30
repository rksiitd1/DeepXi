#!/usr/bin/env python3
from setuptools import setup, find_packages
from pathlib import Path

HERE = Path(__file__).parent
README = (HERE / "README.md").read_text(encoding="utf-8")

setup(
    name="deepxi",
    version="0.1.0",
    description="DeepXi — System & Storage Explorer: read-only disk analysis toolkit",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Ratnesh Kumar Sharma",
    author_email="your-email@example.com",
    url="https://github.com/your-username/DeepXi",
    license="MIT",
    packages=find_packages(exclude=("tests", "examples")),
    python_requires=">=3.9",
    install_requires=[
        "pandas>=1.5",
        "matplotlib>=3.5",
        "squarify>=0.4.3",
        "tqdm>=4.0",
        "xxhash>=3.0",
        "humanfriendly>=10.0",
    ],
    entry_points={
        "console_scripts": [
            "deepxi = deepxi.cli:main",
        ]
    },
    classifiers=[
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
    ],
)
