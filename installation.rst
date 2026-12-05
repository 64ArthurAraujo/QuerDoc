Installation guide
==================

To get the Quernel up and running it's necessary to have some tools
installed beforehand, this guide will assume you are in a linux system,
because it's easier to setup those things there and it is what i use. If
you are using Windows this will probably mostly apply but you will need to
make some thinking yourself or you can use WSL.
 
The tools we are going to need are the following:

* GCC and LD
* NASM 
* QEMU
* GDB
* Make
* Git
* GRUB

================
Getting the code
================

This is the easiest step, you will need to have git installed and then
run the following command:

.. code-block:: bash

    git clone https://github.com/64ArthurAraujo/Quernel.git


==========
GCC and LD
==========

Those can't be your already installed GCC, to compile an operating
system you will need a cross-compile GCC, explaining briefly if you use
the Linux's GCC, the generated kernel will include headers and libraries from
Linux that will be useless because we are not a Linux program. 
Luckily there is no need to compile GCC as a cross compiler yourself
as there is already someone that did this step for us: https://github.com/lordmilko/i686-elf-tools/releases/tag/15.2.0

Download from the release for your OS and extract it. Now that we have the GCC and LD you will
need to change the ``CC`` and ``LD`` variables inside the Quernel's Makefile change both
to the directory that your previously downloaded GCC and LD are at.

====
NASM
====

Little bits of the Quernel are written in assembly (e.g. the multiboot and interrupts) so to compile
it we will also need an assembler, by default Quernel uses `NASM <https://www.nasm.us/>`_ that can probably
be downloaded from your package manager.

====
QEMU
==== 

`QEMU <https://www.qemu.org/>`_ is the virtualization software used to run Quernel by default, you can
get it from the website or from your package manager, no matter which way you downloaded QEMU be sure 
to have the ``qemu-system-i386`` that is what the Quernel uses currently.

===
GDB
===

GDB is not a requirement to run the Quernel but if you are going to tinker with it developing something
it is certanly a must have, differently from GCC your system's GDB will probably work correctly to
debug the Quernel, the Makefile already have a rule called ``make debug`` that does most of the heavylifting 
for you.

====
Make
====

Make is the build system, you probably have it already installed if not you can get from your package manager very
easily.

====
GRUB
====

GRUB is used to create an bootable .iso file for the Quernel, if you are on Windows there is probably a way to get
grub but i am not sure, what you will need exactly is the ``grub2-mkrescue`` command. In Fedora this binary is provided
by the package ``grub2-tools-extra``.

==================
Finally running it
==================

So with all the steps being done, you should probably be able to compile and run the Quernel! Open a terminal
window in the Quernel's directory and run the command

.. code-block:: bash

    make run -j$(nproc)

This command compile and runs all C and Assembly files turn them into a ``ELF`` file, run ``grub2-mkrescue`` to generate
a bootable .iso file and at the end it formats the iso with a additional 256MB ext2 partition that will be the Quernel's
root filesystem. 

If everything is correct you should see something very similar to the image bellow:

.. image:: images/quernel-qemu.png
   :width: 500px
   :scale: 100 %
   :alt: alternate text
   :align: left