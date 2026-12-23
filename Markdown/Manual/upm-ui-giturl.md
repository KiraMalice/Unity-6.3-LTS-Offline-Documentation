---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-ui-giturl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-ui-giturl.html"
source_sha256: 561cfb5cbe5734132caa7d7fedcd75f0987b4ae4d7e7bd811a873b2d7e65e494
---

# Install a UPM package from a Git URL

The Package Manager can load a UPM package from a Git repository on a remote server.

**Note**: If the package is in a private repository, you must configure your environment before continuing. Refer to **Prerequisites** for HTTPS and SSH setup.

## Prerequisites

- Install the [Git client](https://git-scm.com/) (minimum version 2.14.0) on your computer.
- On Windows, add the Git executable path to the `PATH` system environment variable.
- If the target repository tracks files with Git LFS, install the [Git LFS client](https://git-lfs.com/) on your computer.
- If the UPM package is in a private repository:
  - For HTTPS Git URLs, configure your environment for private repositories. Refer to [Use private repositories with HTTPS Git URLs](upm-config-https-git.md).
  - For SSH Git URLs, configure your SSH keys and access. Refer to [Use passphrase-protected SSH keys with SSH Git URLs](upm-config-ssh-git.md).
- Read the information about using [Git dependencies](upm-git.md) in your project.

## Procedure

To install a UPM package from a Git URL:

1. Open the [Package Manager window](upm-ui-access.md), if it’s not already open.
2. Open the **Add** (**+**) menu in the Package Manager’s toolbar.
3. The options for installing packages appear.

   ![Install package from git URL button](../../uploads/Main/upm-ui-giturl.png)


   Install package from git URL button
4. Select **Install package from git URL** from the install menu. A text box and an **Install** button appear.
5. Enter a valid Git URL in the text box. **Note**: If the Git repository uses Git LFS, the imported package might contain pointer files instead of the actual content. Refer to [Git LFS errors](upm-errors.md#lfs-errors). For information about how to construct a valid Git URL, refer to [Git URLs and extended syntax](upm-git.md#syntax). Examples of valid Git URLs include:
   - `https://github.example.com/myuser/myrepo.git` (if your package is in the root of the repository).
   - `https://github.example.com/myuser/myrepo.git?path=/subfolder` (if your package is in a [subfolder](upm-git.md#subfolder) within the repository).
6. Select **Install**.

If Unity was able to install the package successfully, the package now appears in the [package list](upm-ui-list.md) with the **git** label. If Unity wasn’t able to install the package, the [Unity Console](Console.md) displays an error message, such as:

- [No ‘Git’ executable was found](upm-errors.md#git-not-found)
- [Git-lfs: command not found](upm-errors.md#git-lfs)
- [Repository not found](upm-errors.md#bad-url)
- [Couldn’t read Username: terminal prompts disabled](upm-errors.md#prompts-disabled)

Click an error message link to get some help for it on the [Package Manager troubleshooting](upm-errors.md) page.

**Tip**: If you want to check for updates and update your Git dependency to the latest version from the repository, click **Update**. You can also use the [Install package from git URL](upm-ui-giturl.md) menu item to update your Git dependency. For information on Git dependencies, refer to [Locked Git dependencies](upm-git.md#git-locks).

## Additional resources

- [Package types](upm-package-types.md)
- [Add and remove UPM packages or feature sets](upm-ui-actions.md)
- [Add and remove asset packages](upm-ui-actions-ap.md)
