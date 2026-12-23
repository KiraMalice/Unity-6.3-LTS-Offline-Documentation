---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.LoadBytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.LoadBytes.html"
source_sha256: b94e5cc2c477bf6836330458a960bb502e675d3680673ebf818899cfc4a283b0
---

**Method group is Obsolete**

# [SearchIndexer](Search.SearchIndexer.md).LoadBytes

## Declaration

```csharp
Obsolete 


public bool LoadBytes(byte[] bytes,
Action<bool> finished);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bytes | Binary buffer containing the index representation. |
| finished | Callback that triggers when the index is fully loaded. The callback parameters indicates if loading was succesful. |

### Returns

**bool**
Returns false if the index is of an unsupported version or if there was a problem initializing the reading thread.

### Description

Loads the index asynchronously (in another thread) from a binary buffer.

```csharp
using System.IO;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchIndexer_LoadBytes
{
    const string tempIndexPath = "Temp/LoadBytes.db";

    [MenuItem("Examples/SearchIndexer/LoadBytes")]
    public static void Run()
    {
        var si = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
        si.Start();
        var di = si.AddDocument("document 1");
        si.AddNumber("test", 2, 0, di);
        si.Finish(() =>
        {
            File.WriteAllBytes(tempIndexPath, si.SaveBytes());
            // Dispose of the SearchIndexer when you are done with it.
            si.Dispose();
            ReloadIndex();
        });
    }

    private static void ReloadIndex()
    {
        var indexBytes = File.ReadAllBytes(tempIndexPath);
        var si = new SearchIndexer("SearchIndexerExample2", FileUtil.GetUniqueTempPathInProject());

        // Load the search index from a binary stream.
        si.LoadBytes(indexBytes, (success) =>
        {
            Debug.Assert(success);
            Debug.Log($"Index loaded from {indexBytes} bytes");
            // Dispose of the SearchIndexer when you are done with it.
            si.Dispose();
        });
    }
}
```
