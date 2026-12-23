---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.GetMetaInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.GetMetaInfo.html"
source_sha256: 983d09b49a8ec5b3460e46502065b7aad1fcc84f715f763ccf1330acc76d73bf
---

# [SearchIndexer](Search.SearchIndexer.md).GetMetaInfo

## Declaration

```csharp
public string GetMetaInfo(string documentId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentId | Document id of the document. |

### Returns

**string**
Metadata of the document.

### Description

Get metadata of a specific document.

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
