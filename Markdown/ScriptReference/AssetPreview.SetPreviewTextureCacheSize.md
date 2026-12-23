---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPreview.SetPreviewTextureCacheSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPreview.SetPreviewTextureCacheSize.html"
source_sha256: 5fc22f0fc46af60035c1e6b7919bb986d420fab4826432ace8c0268c73ed5aee
---

# [AssetPreview](AssetPreview.md).SetPreviewTextureCacheSize

## Declaration

```csharp
public static void SetPreviewTextureCacheSize(int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | The number of previews that can be loaded into the cache before the least used previews are being unloaded. |

### Description

Set the asset preview cache to a size that can hold all visible previews on the screen at once.

If showing previews in a scrollpane make sure the cache larger than the count of the visible previews otherwise flickering will occur since least used previews will be unloaded to make space in the cache.
