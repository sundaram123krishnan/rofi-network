from setuptools import setup, find_packages

setup(
    name="rofi-wifi",
    version="1.0.1",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "rofi-wifi=rofi_wifi.main:main",
        ],
    },
    install_requires=[],
    author="Sundaram",
    description="A rofi-based WiFi manager",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: POSIX :: Linux",
    ],
    license="MIT",
    python_requires='>=3.6',
)
