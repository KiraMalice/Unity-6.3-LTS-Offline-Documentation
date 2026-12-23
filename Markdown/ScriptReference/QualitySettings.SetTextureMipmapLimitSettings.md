---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.SetTextureMipmapLimitSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.SetTextureMipmapLimitSettings.html"
source_sha256: 2fdd595e142335a7d8783c4e1aeecbfb7099b92f87460afc4ed7a5f4c75639eb
---

# [QualitySettings](QualitySettings.md).SetTextureMipmapLimitSettings

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void SetTextureMipmapLimitSettings(string groupName,
TextureMipmapLimitSettings textureMipmapLimitSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| groupName | Name of the texture mipmap limit group to modify. |
| textureMipmapLimitSettings | The new texture mipmap limit settings to apply. |

### Description

Applies new [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) to the indicated texture mipmap limit group.

Throws an exception if Unity cannot find `groupName`.  
  
At run time, if [TextureMipmapLimitSettings.limitBias](TextureMipmapLimitSettings-limitBias.md) corresponds to a mip level that has been stripped, Unity sets the value to the closest mip level that has not been stripped.
For additional information regarding mipmap stripping, see [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md).  
  
Additional resources: [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md), [GetTextureMipmapLimitSettings](QualitySettings.GetTextureMipmapLimitSettings.md).
