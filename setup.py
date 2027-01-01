import setuptools

from setuptools.command.bdist_wheel import bdist_wheel


class PlatformWheel(bdist_wheel):
    def finalize_options(self):
        super().finalize_options()
        self.root_is_pure = False


setuptools.setup(
    name='milvus',
    author='Milvus Team',
    author_email='milvus-team@zilliz.com',
    description='Embedded Version of Milvus',
    version='2.1.0',
    cmdclass={"bdist_wheel": PlatformWheel},
    url='https://github.com/milvus-io/embd-milvus',
    license='Apache-2.0',
    packages=setuptools.find_packages(),
    include_package_data=True,
    package_dir={'milvus': 'milvus'},
    package_data={
        'milvus': ['bin/*.*', 'configs/*.*', 'lib/*.*', 'examples/*.*'],
    },
    install_requires=['pymilvus==2.1.3'],
    python_requires=">=3.10",
)
