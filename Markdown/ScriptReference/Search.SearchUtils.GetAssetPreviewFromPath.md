---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetAssetPreviewFromPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetAssetPreviewFromPath.html"
source_sha256: bd10a4ec479de38d0c07ec77b8315c7b3f128d9689d88ba69c574422f2413fc1
---

# [SearchUtils](Search.SearchUtils.md).GetAssetPreviewFromPath

## Declaration

```csharp
public static Texture2D GetAssetPreviewFromPath(string path,
Search.FetchPreviewOptions previewOptions);
```

## Declaration

```csharp
public static Texture2D GetAssetPreviewFromPath(string path,
Vector2 previewSize,
Search.FetchPreviewOptions previewOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Asset path. |
| previewOptions | Additional preview options. |
| previewSize | Request size of the preview. This is useful for the [DisplayMode.Grid](Search.DisplayMode.Grid.md) view. |

### Returns

**Texture2D**
Preview texture.

### Description

Returns a preview texture to be used in the search view.

See [SearchProvider.fetchPreview](Search.SearchProvider-fetchPreview.md).
