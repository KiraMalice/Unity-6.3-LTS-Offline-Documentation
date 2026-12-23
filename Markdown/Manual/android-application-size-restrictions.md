---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-application-size-restrictions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-application-size-restrictions.html"
source_sha256: a8c225cd297e91c22d40c8ea81d0dbc2930b4eba8fadb82158fca54a8880162b
---

# Android application size restrictions

Split the assets of a large Android application so that it meets the size limits of the service you distribute it through.

Digital distribution services set a maximum download size, so a large application must deliver some assets separately. The method depends on your publishing format: APK builds use expansion files, and Android App Bundle builds use Play Asset Delivery.

The following topics compare these methods and explain how to set up each one. For the size limits, refer to [Deliver Android applications on Google Play](android-distribution.md).

| **Topic** | **Description** |
| --- | --- |
| **[Introduction to asset splitting](android-asset-splitting.md)** | Understand the asset splitting options available in each Android publishing format. |
| **[APK expansion files](android-OBBsupport.md)** | Understand what APK expansion files are and how to work with them in a Unity Android application. |
| **[Play Asset Delivery](play-asset-delivery.md)** | Understand what Play Asset Delivery is and how to use it to split the assets of a Unity Android application. |

## Additional resources

- [Building and delivering for Android](android-building-and-delivering.md)
- [Optimization for Android](android-optimization.md)
- [Developing for Android](android-developing.md)
