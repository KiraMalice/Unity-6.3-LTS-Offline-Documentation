---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetSceneObjectPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetSceneObjectPreview.html"
source_sha256: 14199f83eda224d1f289108d295ab9c9415285846615a1aa6940439c22dabd34
---

# [SearchUtils](Search.SearchUtils.md).GetSceneObjectPreview

## Declaration

```csharp
public static Texture2D GetSceneObjectPreview(GameObject obj,
Vector2 size,
Search.FetchPreviewOptions options,
Texture2D thumbnail);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | Scene object instance. |
| size | Preview size. |
| options | Preview options. |
| thumbnail | Any existing thumbnail in case we cannot obtain a scene object preview. |

### Returns

**Texture2D**
Object preview or thumbnail fallback.

### Description

Returns a scene object preview to be used in the search view.

See [SearchProvider.fetchPreview](Search.SearchProvider-fetchPreview.md).
