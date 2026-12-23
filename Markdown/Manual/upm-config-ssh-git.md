---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-config-ssh-git.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-config-ssh-git.html"
source_sha256: 0bf505240764ec4cf28c8b712f0cba1b6e04735d1eabe4e0c556f7a09f60202d
---

# Use passphrase-protected SSH keys with SSH Git URLs

When you use Git to access a private repository over SSH, Git uses an SSH client to establish a secure connection with the server. While establishing the connection, Git uses your configured SSH key during the SSH handshaking phase. During this phase, the SSH client needs to be able to read your key. However, if you encrypted your key with a passphrase, the SSH client can’t use the key directly. In this case, you’re prompted to type in the passphrase in the terminal. After you enter the correct passphrase, the SSH connection completes and the Git command runs using that connection.

When the Unity Package Manager fetches packages using Git URLs, there’s no interface for you to enter credentials requested by the SSH client. As a result, if you protected your SSH key file with a passphrase, the SSH client fails to establish the connection and Git reports an error. To solve this, an authentication agent for SSH must be running and loaded with the SSH key, so that the SSH client can use it without requiring its passphrase.

The method varies, depending on your operating system and the SSH client that you use:

| **Topic** | **Description** |
| --- | --- |
| **[Load SSH keys automatically on Windows (OpenSSH)](upm-config-ssh-git-win.md)** | Reference for loading SSH keys if you use Windows 10 or later and its built-in OpenSSH client. |
| **[Load SSH keys automatically on Windows (PuTTY)](upm-config-ssh-git-putty.md)** | Reference for loading SSH keys if you use Windows and PuTTY and its authentication agent (Pageant). |
| **[Load SSH keys automatically on macOS](upm-config-ssh-git-mac.md)** | Reference for loading SSH keys if you use macOS. |

## Additional resources

- [Use private repositories with HTTPS Git URLs](upm-config-https-git.md)
- [Troubleshooting Git issues](upm-errors.md#git-not-found)
