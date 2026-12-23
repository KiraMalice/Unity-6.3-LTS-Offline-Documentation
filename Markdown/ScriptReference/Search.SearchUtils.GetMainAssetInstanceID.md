---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetMainAssetInstanceID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetMainAssetInstanceID.html"
source_sha256: 064298052e95eda2098bff1be53026f6620559535518c61a7f502a33cd71be01
---

# [SearchUtils](Search.SearchUtils.md).GetMainAssetInstanceID

## Declaration

```csharp
public static int GetMainAssetInstanceID(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Asset path. |

### Returns

**int**
Instance ID.

### Description

Returns an asset instance ID.

This function try not to load the asset if possible.
