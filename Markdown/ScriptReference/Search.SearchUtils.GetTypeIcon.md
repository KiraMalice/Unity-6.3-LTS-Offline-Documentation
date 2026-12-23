---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetTypeIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetTypeIcon.html"
source_sha256: c8f1cdbf555164dabe982ce0ebc927fe3acf1a7b4a5d5ecfcfb499c6aec4ed13
---

# [SearchUtils](Search.SearchUtils.md).GetTypeIcon

## Declaration

```csharp
public static Texture2D GetTypeIcon(ref Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Type. |

### Returns

**Texture2D**
Icon for that type.

### Description

Returns a thumbnail for a given type that can be displayed in a search view. See [SearchProvider.fetchThumbnail](Search.SearchProvider-fetchThumbnail.md).

For search we use an icon cache for types.
