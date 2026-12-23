---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformIcon.SetTextures.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformIcon.SetTextures.html"
source_sha256: d1899a1402ad2e7d775ee5bd6b683c8cc5f60d2c4b200f48443e6bb3d98ce0e9
---

# [PlatformIcon](PlatformIcon.md).SetTextures

## Declaration

```csharp
public void SetTextures(params Texture2D[] textures);
```

### Parameters

| Parameter | Description |
| --- | --- |
| textures | Must be an array of size [PlatformIcon.maxLayerCount](PlatformIcon-maxLayerCount.md). |

### Description

Assign all available icon layers.

Will overwrite all the currently set icon layers.
Texture files must be stored in the project and instances obtained using [AssetDatabase.LoadAssetAtPath](AssetDatabase.LoadAssetAtPath.md).
