---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchFlags.Synchronous.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchFlags.Synchronous.html"
source_sha256: 91ac8f1aaec8a58a2fa931a76725bd38f1094b0ff66cc8f3b52dfa85edb2e954
---

# [SearchFlags](Search.SearchFlags.md).Synchronous

## Declaration

```csharp

```

### Description

Search items are fetched synchronously. This can take a long time for some [SearchProvider](Search.SearchProvider.md) (like asset). Use at your own risk.

```csharp
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

public class SearchFlags_Synchronous
{
    [MenuItem("Examples/SearchFlags/Synchronous")]
    static void Run()
    {
        using (var searchContext = SearchService.CreateContext("menu", "Create"))
        {
            // ***IMPORTANT***: Synchronous search can take a long time to resolve depending on the provider (especially assets).
            // Unity suggests using SearchService.Request.

            // Initiate the query and get the results.
            var results = SearchService.GetItems(searchContext, SearchFlags.Synchronous);

            foreach (var searchItem in results)
                Debug.Log(searchItem.GetDescription(searchContext));
        }
    }
}
```
