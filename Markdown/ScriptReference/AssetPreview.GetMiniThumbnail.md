---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPreview.GetMiniThumbnail.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPreview.GetMiniThumbnail.html"
source_sha256: 9b4fc30a3337c42fa2fd20ba8c8776236a936c3b7b88b0eb5f3be263a0c46577
---

# [AssetPreview](AssetPreview.md).GetMiniThumbnail

## Declaration

```csharp
public static Texture2D GetMiniThumbnail(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object instance to return an icon for. |

### Returns

**Texture2D**
A custom icon if the passed object has one, otherwise a fallback icon for its type. If the object is a Texture2D, then it is treated as its own thumbnail, and the full size texture including channel packing is returned.

### Description

Obtains a small icon for a specific object instance.

This resolves the most specific image available for the instance. Objects with a custom icon such as GameObjects, prefabs by type, MonoBehaviour and ScriptableObject scripts via a picked icon or the Icon attribute, lights by type, or material variants return that icon. A Texture2D is a special case: it returns the texture itself at full size, including any channel packing, so normal maps and other non-color textures appear with incorrect colors.
The image returned isn't the image displayed in the Project window (which uses [AssetDatabase.GetCachedIcon](AssetDatabase.GetCachedIcon.md) and [AssetPreview.GetAssetPreview](AssetPreview.GetAssetPreview.md)). For a correct, icon-sized texture image, use [AssetDatabase.GetCachedIcon](AssetDatabase.GetCachedIcon.md), which is synchronous and always available. For a large, rendered preview, use [AssetPreview.GetAssetPreview](AssetPreview.GetAssetPreview.md), which is loaded asynchronously and returns null until rendering finishes. For a plain type icon that never returns instance pixels use [AssetPreview.GetMiniTypeThumbnail](AssetPreview.GetMiniTypeThumbnail.md).
