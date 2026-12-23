---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/package-manager-caches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/package-manager-caches.html"
source_sha256: c4d0ff7b60db496b7c2a2d21ba7811d834375c930b83bdf62ceb32ae3473fac4
---

# Package Manager caches

The Unity Package Manager uses a global cache to store the package contents and metadata for packages in the Unity Package Manager (UPM) format.

The Package Manager maintains a separate cache for asset packages in the `.unitypackage` format.

These caches make reusing and sharing packages more efficient, and allows you to install and update stored packages even when offline.

| **Topic** | **Description** |
| --- | --- |
| **[Global cache](upm-cache.md)** | Learn about the cache for UPM packages, its location, and structure. |
| **[Customize the global cache](upm-config-cache.md)** | Customize the location and size of the global cache. |
| **[Customize the asset package cache location](upm-config-cache-as.md)** | Customize the location of the asset package cache. |

## Additional resources

- [Package types](upm-package-types.md)
