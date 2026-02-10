from setuptools import setup,find_packages
setup(name="nullsec-payload-ghostnetwork",version="2.0.0",author="bad-antics",description="WiFi ghost/hidden network detection",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
