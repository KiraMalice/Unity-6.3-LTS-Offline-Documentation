---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPreview.GetMiniTypeThumbnail.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPreview.GetMiniTypeThumbnail.html"
source_sha256: d2ed2bbf644dde35c398856fb0058f11319a2e5c9d29e5ebe366ca164e9fb067
---

# [AssetPreview](AssetPreview.md).GetMiniTypeThumbnail

## Declaration

```csharp
public static Texture2D GetMiniTypeThumbnail(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The class type to return the icon for, for example typeof(Texture2D) or typeof(GameObject). |

### Returns

**Texture2D**
The icon of the type as a Texture2D object.

### Description

Obtains the generic icon for the given type.
