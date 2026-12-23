---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformIcon.SetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformIcon.SetTexture.html"
source_sha256: 99d74d74ec81df24e620956473193ef8a66b4d80ab11c6a2f79c26025382d7c1
---

# [PlatformIcon](PlatformIcon.md).SetTexture

## Declaration

```csharp
public void SetTexture(Texture2D texture,
int layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer | Cannot be larger than [PlatformIcon.maxLayerCount](PlatformIcon-maxLayerCount.md). |

### Description

Assign a texture to the specified layer.

Texture file must be stored in the project and instance obtained using [AssetDatabase.LoadAssetAtPath](AssetDatabase.LoadAssetAtPath.md).
