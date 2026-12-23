---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.IsIndexReady.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.IsIndexReady.html"
source_sha256: c979b509f513ed0ac9cadc897ecd39de54cbb8814ad49529f1a920a56ffddaed
---

# [SearchService](Search.SearchService.md).IsIndexReady

## Declaration

```csharp
public static bool IsIndexReady(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Unique name of the index. This name usually matches the one displayed in the Search Index Manager or the one used to invoke [SearchService.CreateIndex](Search.SearchService.CreateIndex.md). |

### Returns

**bool**
Returns true if the search index is ready to be used.

### Description

Indicates if a search index is ready to be used.

When a search index is ready to be used, you can use [SearchService.Request](Search.SearchService.Request.md) with `p: a:<name\_of\_the\_index> filters...` to only search that index's data.
