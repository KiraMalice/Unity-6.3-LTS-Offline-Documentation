---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchFlags.NoIndexing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchFlags.NoIndexing.html"
source_sha256: 75d55a5ed9f7b0c9ae11f3ba48005d2fe29f73c569b4f4ebd1535aeb8fe3857c
---

# [SearchFlags](Search.SearchFlags.md).NoIndexing

## Declaration

```csharp

```

### Description

Prevents the search from using indexing. Asset Provider will use its builtin Find in Files provider.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

public class SearchFlags_NoIndexing
{
    [MenuItem("Examples/SearchFlags/NoIndexing")]
    public static void RequestAll()
    {
        // Find all assets matching the word Search without using any indexed data (will rely on the Find Files provider).
        SearchService.Request("p: Search", (SearchContext context, IList<SearchItem> items) =>
        {
            foreach (var item in items)
                Debug.Log(item);
        }, SearchFlags.NoIndexing);
    }
}
```
