---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/asset-store-publishing-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/asset-store-publishing-introduction.html"
source_sha256: a04ef604032157c67084f75f1dc71c7c3622b34614fbf135c1ef9155dca901a5
---

# Introduction to publishing Asset Store packages

The Asset Store supports packages in the [asset package](AssetPackages.md) (`.unitypackage`) format, and in the [Unity Package Manager (UPM)](upm-concepts.md) format.

Both package types have their advantages, as follows:

- **Asset packages**: Best for one-off imports or sharing assets without setting up a package registry and requires fast one-off iterations. It is suited for content assets such as 3D models, UI elements that end players interact with. For more information about publishing asset packages, refer to [Publish an asset package on the Asset Store](AssetStorePublishing.md).
- **Unity Package Manager (UPM) packages**: Can be versioned, and excluded from source control. Use UPM when you need version control, dependency management, or plan to maintain the package across multiple projects. For more information about publishing UPM packages, refer to [Publish a UPM package on the Asset Store](asset-store-upm.md).

Both workflows require you to [create an Asset Store publisher profile](AssetStoreCreateAcct.md) before you can publish your package to the Asset Store.

## Additional resources

- [Publish an asset package on the Asset Store](AssetStorePublishing.md)
- [Publish a UPM package on the Asset Store](asset-store-upm.md)
- [Set up an Asset Store publisher profile](AssetStoreCreateAcct.md)
