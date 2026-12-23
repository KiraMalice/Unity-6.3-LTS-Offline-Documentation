---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-graphicsDeviceVendorID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-graphicsDeviceVendorID.html"
source_sha256: d3400fb8eece6929aab72415b65b34fca593dc7e0cc49858cf0e515d707daaec
---

# [SystemInfo](SystemInfo.md).graphicsDeviceVendorID

## Declaration

```csharp
public static int graphicsDeviceVendorID;
```

### Description

The identifier code of the graphics device vendor (Read Only).

This is the PCI vendor ID of the user's graphics card. This number uniquely identifies a
particular graphics card maker. The number is the same across operating systems and driver versions.  
  
Note that device IDs are only implemented on PC (Windows/Mac/Linux) platforms and Android when running Vulkan; on other
platforms you'll have to do name-based detection if needed.  
  
See [pci-ids.ucw.cz](http://pci-ids.ucw.cz/read/PC/) for a list of vendor IDs.  
  
Additional resources: [SystemInfo.graphicsDeviceID](SystemInfo-graphicsDeviceID.md), [SystemInfo.graphicsDeviceVendor](SystemInfo-graphicsDeviceVendor.md).
