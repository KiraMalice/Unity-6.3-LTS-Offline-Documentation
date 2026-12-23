---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.GetTextureMipmapLimitSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.GetTextureMipmapLimitSettings.html"
source_sha256: 0187edfd31a6c675ef51d9eac3aa1ff3c73eb6613d742840443130d6c73d0993
---

# [QualitySettings](QualitySettings.md).GetTextureMipmapLimitSettings

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static TextureMipmapLimitSettings GetTextureMipmapLimitSettings(string groupName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| groupName | Name of the texture mipmap limit group to scan. |

### Returns

**TextureMipmapLimitSettings**
Structure containing the settings for the indicated `groupName`.

### Description

Retrieves a copy of the TextureMipmapLimitSettings from a texture mipmap limit group.

Throws an exception if Unity cannot find `groupName`.  
  
Additional resources: [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md), [SetTextureMipmapLimitSettings](QualitySettings.SetTextureMipmapLimitSettings.md).
