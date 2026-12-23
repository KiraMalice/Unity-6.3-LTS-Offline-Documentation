---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-graphicsDeviceID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-graphicsDeviceID.html"
source_sha256: bace3a70f2e91bc1e63fc9d0f3efb263e8b318660b829b9e7e42e22740229d6b
---

# [SystemInfo](SystemInfo.md).graphicsDeviceID

## Declaration

```csharp
public static int graphicsDeviceID;
```

### Description

The identifier code of the graphics device (Read Only).

This is the PCI device ID of the user's graphics card. Together with [SystemInfo.graphicsDeviceVendorID](SystemInfo-graphicsDeviceVendorID.md),
this number uniquely identifies a particular graphics card model. The number is the same across operating
systems and driver versions.  
  
Note that device IDs are only implemented on PC (Windows/Mac/Linux) platforms and on Android when running Vulkan; on other
platforms you'll have to do name-based detection if needed.  
  
See [pci-ids.ucw.cz](http://pci-ids.ucw.cz/read/PC/) for a list of device IDs.  
  
Additional resources: [SystemInfo.graphicsDeviceVendorID](SystemInfo-graphicsDeviceVendorID.md), [SystemInfo.graphicsDeviceName](SystemInfo-graphicsDeviceName.md).
