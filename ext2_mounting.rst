Ext2: How mounting works 
========================

The ext file system is the main filesystem that is implemented by the Quernel,
the reason is because it's simple and well documented which makes the process of developing
it less painful. Currently the Quernel supports only the second version of the
ext filesystem.

The Quernel tries organizes the file systems very similarly to Linux, if you have seen it
already some time it will be very familiar, bellow is the structure of the ``fs/ext2`` folder:

.. code-block:: bash
    
    fs/ext2
    ├── balloc.c # Block allocation
    ├── dir.c # Directory related operations (e.g. ext2_find_entry)
    ├── ext2.h # Header use to share functions between files (e.g. a function in dir.c depends on a function in balloc.c)
    ├── file.c # File related operations (e.g. create/write file)
    ├── ialloc.c # Inode allocation
    ├── inode.c # Inode operations (e.g. getting a inode struct from an inode number)
    ├── namei.c # More abstract operations (e.g. file lookup, path resolving, dir creation)
    └── super.c # Operations on blocks and the mounting of the filesystem

The only file that is important to us right now is the super.c file, because it contains the ``ext2_mount`` routine.
When the kernel starts it calls the ``do_mount_root`` function that receives a root_dev pointer as the single argument.

To explain how disk volumes work would be necessary another doc page for that reason i will refrain to do that, if i end up
creating that page i'll reference it here probably. 

The execution flow is the following ``do_mount_root -> mount_drive -> ext2_mount``,
the ``mount_drive`` routine iterates through all the partitions on the specified disk that it has identified using gpt and tries to
mount every supported filesystem at root_dev's ``volume->fs`` which is a generic pointer.

=============
Mount process
=============

Our ``ext2_mount`` receives two arguments: A pointer to a ``ext2_t`` and a pointer to a ``partition_t``, the partition type
is the current partition that the ``mount_drive`` is iterating, and the ``ext2_t`` and empty pointer that is where our mount
command will write to. This ``ext2_t`` is defined as bellow:

.. code-block:: C
    
    typedef struct
    {
        partition_t part;
        ext2_super_block sb;
        ext2_group_desc *bgd;
        uint32_t block_size;
        uint32_t inode_size;
        uint32_t group_count;
        ext2_inode root_inode; /* The root directory inode */
    } ext2_t;

First the mount function reads the second sector of the current disk partition and store it's value into a buffer, that
should be where the superblock is at, but it seems to vary if the disk uses 512 byte sectors or not, for QEMU's hda sector 2 works, 
this will probably need to be dealed in a more dynamic way. 

TLDR: Either the superblock starts at sector 1 or sector 2.

.. code-block:: C
    
    int ext2_mount(ext2_t *fs, partition_t *part)
    {
        uint8_t sec[1024] __aligned(2);

        if (read_partition(part, 2, sec) != 0)
        {
            pr_err("Failed to read the superblock!\n");
            return -1;
        }
    ...
    }

Then we cast the raw sector into a ``ext2_super_block`` pointer so we can check if it's
actually a ext2 superblock or not. The superblock type has a field called signature,
in Linux i think it's called magic, with that field we can check if the superblock contains
actually valid data or not, if the superblock is valid the signature's value should be equal to
``0xEF53``.

.. code-block:: C

    ...
    const ext2_super_block *sb = (const ext2_super_block *)sec;

    if (sb->signature != EXT2_SIG) // EXT2_SIG = 0xEF53
    {
        return -2;
    }
    ...

After we have ensured that the we are dealing with the ext2 filesystem we can starting mounting the filesystem,
we calculate the block size, the number of groups, save the partition and the superblock, and read at the end
the BGDT of all blocks.

.. code-block:: C 
    
    ...
    fs->block_size = 1024u << sb->log_block_size;
    fs->group_count = (sb->blocks_count + sb->blocks_per_group - 1) / sb->blocks_per_group;
    fs->inode_size = (sb->rev_level == 0) ? 128 : sb->s_inode_size;
    fs->part = *part;
    fs->sb = *sb;

    if (fs->group_count > EXT2_MAX_GROUPS)
    {
        pr_err("ext2: too many block groups (%i)\n", fs->group_count);
        return -1;
    }

    uint32_t start_block = fs->sb.first_data_block + 1;
    uint32_t table_bytes = fs->group_count * sizeof(ext2_group_desc);
    uint32_t table_blocks = (table_bytes + fs->block_size - 1) / fs->block_size;

    fs->bgd = kmalloc(table_blocks * fs->block_size + 64);
    memset(fs->bgd, 0xAA, table_blocks * fs->block_size);
    if (!fs->bgd)
        return -1;

    for (uint32_t i = 0; i < table_blocks; i++)
    {
        if (ext2_read_block(fs, start_block + i, (uint8_t *)fs->bgd + i * fs->block_size) != 0)
        {
            kfree(fs->bgd);
            return -1;
        }
    }
    ...

With that being done we have successfully mounted the ext2 filesystem! But before the function
returns success we make some adjustments: we pre-read the inode of the root dir and if not 
testing, we set the superblock's ``mount_time``, ``write_time`` increase the ``mount_time`` and 
finally we write those changes that we made to the superblock with the function ``ext2_write_super_block``

.. code-block:: C 
    
    ...
    // Pre read the root inode
    ext2_iget(fs, EXT2_ROOT_INO, &(fs->root_inode));

    // Increasing the mount_time, write_time and mount_count each time this function 
    // is called causes objects to be actually different in the ext2 test, for that 
    // reason we disable this behaviour when the tests are enabled so they can pass.
    #if !QUER_QTEST
        fs->sb.mount_time = unix_time_now();
        fs->sb.write_time = unix_time_now();
        fs->sb.mount_count += 1;

        ext2_write_super_block(fs);
    #endif
        return 0;
