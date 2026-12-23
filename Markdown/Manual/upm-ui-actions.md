---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-ui-actions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-ui-actions.html"
source_sha256: 33492c7fb454b036e357c51f27af64f01b68372b423221c5bcc74fe5d0cf01b1
---

# Add and remove UPM packages or feature sets

You can perform a variety of package management tasks by using the Package Manager window.

Follow these tasks to manage UPM packages or feature sets. For information about managing asset packages, refer to [Add and remove asset packages](upm-ui-actions-ap.md).

| **Topic** | **Description** |
| --- | --- |
| **[Install a feature set from the Unity registry](fs-install.md)** | Install a feature set from the Features expander in the Package Manager window. |
| **[Install a UPM package from a registry](upm-ui-install.md)** | Install a package from the Unity registry or a scoped registry. |
| **[Install a UPM package from the Asset Store](upm-ui-install2.md)** | Install UPM packages that you acquired from the Asset Store. |
| **[Install a UPM package from a local folder](upm-ui-local.md)** | Load a UPM package from a local folder on your computer. |
| **[Install a UPM package from a local tarball file](upm-ui-tarball.md)** | Load a UPM package from a tarball file stored locally. |
| **[Install a UPM package from a Git URL](upm-ui-giturl.md)** | Load a UPM package from a Git repository on a remote server. |
| **[Install a UPM package by name](upm-ui-quick.md)** | Install a UPM package using its exact name. |
| **[Remove a UPM package from a project](upm-ui-remove.md)** | Remove a direct dependency from your project manifest. |
| **[Switch to another version of a UPM package](upm-ui-update.md)** | Update an installed UPM package to a different version. |

The procedures described in these sections obscure a lot of the details of what the Package Manager is actually doing behind the scenes. The Package Manager window provides a visual interface to install and uninstall packages. The Package Manager installs and uninstalls packages by adding and removing packages as project dependencies in your [project’s manifest](upm-manifestPrj.md). When it adds a package, it selects the correct version to install. The version that Package Manager selects doesn’t always match the version you indicated. For more information, refer to [Package dependency and resolution](upm-dependencies.md).

## Additional resources

- [Package types](upm-package-types.md)
- [Add and remove asset packages](upm-ui-actions-ap.md)
- [Disable a built-in package](upm-ui-disable.md)
- [Perform an action on multiple packages or feature sets](upm-ui-multi.md)
