---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.SkipEntry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.SkipEntry.html"
source_sha256: b4291112bc0c7a574d0539e2fae4376193f8d9ff358e5bd4ffe93f70c6053de2
---

# [SearchIndexer](Search.SearchIndexer.md).SkipEntry

## Declaration

```csharp
public bool SkipEntry(string document,
bool checkRoots);
```

### Parameters

| Parameter | Description |
| --- | --- |
| document | Path of a document. |
| checkRoots | Check Roots. |

### Returns

**bool**
Returns true if the document doesn't need to be indexed.

### Description

Called when the index is built to see if a specified document needs to be indexed. See [SearchIndexer.skipEntryHandler](Search.SearchIndexer-skipEntryHandler.md).
