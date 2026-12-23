---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.SetMetaInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.SetMetaInfo.html"
source_sha256: b2c7ed6a7f939376dabd997ee31569f059c9615cc797de9189f1755408b89330
---

# [SearchIndexer](Search.SearchIndexer.md).SetMetaInfo

## Declaration

```csharp
public void SetMetaInfo(string documentId,
string metadata);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentId | Id of a document. |
| metadata | Metadata to bind to that document. |

### Description

Set arbiraty metadata on a specific document.

```csharp
using UnityEditor;
using UnityEditor.Search;

/// <summary>
/// Use GetMetaInfo to store some additional data about a specific document within the index db
/// that you can retrieve later if needed.
/// </summary>
static class Example_SearchIndexer_GetMetaInfo
{
    [MenuItem("Examples/SearchIndexer/GetMetaInfo")]
    public static void Run()
    {
        using var si = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
        si.Start();
        var newDocumentId = System.Guid.NewGuid().ToString("N");
        var di = si.AddDocument(newDocumentId);
        si.SetMetaInfo(newDocumentId, "Please save this data for later");
        si.Finish(removedDocuments: null);
    }
}
```
