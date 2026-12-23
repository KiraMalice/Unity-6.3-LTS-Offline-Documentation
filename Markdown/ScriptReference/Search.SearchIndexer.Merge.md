---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.Merge.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.Merge.html"
source_sha256: 5a7c24d33edb064a9bbe32fb5e9fad96cb4ec01771b4d70cd9bc1f41513cf3c2
---

# [SearchIndexer](Search.SearchIndexer.md).Merge

## Declaration

```csharp
public void Merge(string[] removeDocuments,
Search.SearchIndexer other,
int baseScore,
Action<int,SearchIndexer,int> documentIndexing);
```

### Parameters

| Parameter | Description |
| --- | --- |
| removeDocuments | Documents to be removed as part of the merge operation. Can be null or empty. |
| other | The other index to be merged into the current one. |
| baseScore | Base score to give to all the merged indexes. |
| documentIndexing | Utility callback used to inject last minutes indexes before merging the indexes of a document. |

### Description

Merge a search index content into the current index.

This is especially useful to do incremental updates of an index.
