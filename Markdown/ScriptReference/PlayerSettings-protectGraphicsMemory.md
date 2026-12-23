---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-protectGraphicsMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-protectGraphicsMemory.html"
source_sha256: 5f0710612711a2998c94a12ba480c76489b4144789ac9b783c0cf8e1f07a0fa5
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).protectGraphicsMemory

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static bool protectGraphicsMemory;
```

### Description

Protect graphics memory.

When enabled, graphics memory will be protected from external reading, if supported by the device and platform. This will ensure users can not take screenshots for instance. On Android, this requires a device that supports the EGL\_PROTECTED\_CONTENT\_EXT extension.
