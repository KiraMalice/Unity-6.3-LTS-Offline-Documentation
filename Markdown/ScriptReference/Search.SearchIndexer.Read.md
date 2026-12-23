---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.Read.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.Read.html"
source_sha256: 63f3655e98f9c4006322d3dced715c4f4d9c1af2dc1519282a7fd71248605068
---

**Method group is Obsolete**

# [SearchIndexer](Search.SearchIndexer.md).Read

## Declaration

```csharp
Obsolete 


public bool Read(Stream stream,
bool checkVersionOnly);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The stream to read the index from. |
| checkVersionOnly | If true, verifies the version of the index. |

### Returns

**bool**
Returns false if the version of the index is not supported.

### Description

Reads a stream and populates the index from it.

```csharp
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchIndexer_Read
{
    [MenuItem("Examples/SearchIndexer/Read")]
    public static void Run()
    {
        var si = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
        si.Start();
        si.AddDocument("document 1");
        si.AddDocument("document 2");
        si.Finish(() =>
        {
            File.WriteAllBytes("Temp/Read.index", si.SaveBytes());
            // Dispose of the SearchIndexer when you are done with it.
            si.Dispose();

            // Stream the index from disk but only check if the stream is valid.
            using (var fileStream = new FileStream("Temp/Read.index", FileMode.Open, FileAccess.Read, FileShare.Read))
            {
                using var copyIndex = new SearchIndexer("SearchIndexerExample2", FileUtil.GetUniqueTempPathInProject());
                Debug.Assert(copyIndex.Read(fileStream, checkVersionOnly: true));
            }

            // Completely stream the index from disk.
            using (var fileStream = new FileStream("Temp/Read.index", FileMode.Open, FileAccess.Read, FileShare.Read))
            {
                using var copyIndex = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
                Debug.Assert(copyIndex.Read(fileStream, checkVersionOnly: false));
                Debug.Assert(copyIndex.GetDocument(0).id == "document 1");
            }
        });
    }
}
```
