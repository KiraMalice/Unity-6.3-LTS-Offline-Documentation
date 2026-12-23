---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.GetDocument.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.GetDocument.html"
source_sha256: 778679ab2046b7bcc6c24f92dfd8e60e6ec50232a58138442f4c45f6a0100ac9
---

# [SearchIndexer](Search.SearchIndexer.md).GetDocument

## Declaration

```csharp
public Search.SearchDocument GetDocument(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Valid index of the document to access. |

### Returns

**SearchDocument**
Indexed search document.

### Description

Returns a search document by its index.

```csharp
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchIndexer_GetDocument
{
    [MenuItem("Examples/SearchIndexer/GetDocument")]
    public static void Run()
    {
        var si = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
        si.Start();
        si.AddDocument("document 1");
        si.AddDocument("document 2");
        si.AddDocument("document 3");
        si.Finish(() =>
        {
            // Enumerate all documents
            for (int di = 0; di < si.documentCount; ++di)
            {
                var doc = si.GetDocument(di);
                Debug.Assert(doc.id.StartsWith("document"));
                Debug.Log(doc.id);
            }

            // Dispose of the SearchIndexer when you are done with it.
            si.Dispose();
        });
    }
}
```
