---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPreview.IsLoadingAssetPreviews.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPreview.IsLoadingAssetPreviews.html"
source_sha256: eb26b490a32dcd1cc37a0375237a8d85e7cfee4774cc67c61922c550a01c8d4d
---

# [AssetPreview](AssetPreview.md).IsLoadingAssetPreviews

## Declaration

```csharp
public static bool IsLoadingAssetPreviews();
```

### Returns

**bool**
True if any requested previews are still loading, otherwise false.

### Description

Checks whether any requested previews are still loading. Previews load asynchronously, so poll this and repaint when they finish.
