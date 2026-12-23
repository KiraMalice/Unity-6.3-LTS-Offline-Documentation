---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.IsReady.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.IsReady.html"
source_sha256: 70c0b238eda7e6f047036479be91b08d24b438cafef2f5a2ff2156d53a7ccdf7
---

# [SearchIndexer](Search.SearchIndexer.md).IsReady

## Declaration

```csharp
public bool IsReady();
```

### Returns

**bool**
Returns true if the index is ready for search.

### Description

Indicates if the index is fully built, up to date, and ready for search.

```csharp
using System.Linq;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchIndexer_IsReady
{
    [MenuItem("Examples/SearchIndexer/IsReady")]
    public static void Run()
    {
        // Create an indexer and wait for indexing to complete in the current thread.
        using var si = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
        si.Start();
        si.AddDocument("document 1");
        si.AddDocument("document 2");
        si.Finish();
        while (!si.IsReady())
            ;
        Debug.Log("Indexing is completed");
    }
}
```
