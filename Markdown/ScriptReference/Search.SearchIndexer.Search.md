---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.Search.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.Search.html"
source_sha256: e76cedde27c00296f584810fd17f85a4ff64a50c61b10f1e9dee5344ce353d2f
---

# [SearchIndexer](Search.SearchIndexer.md).Search

## Declaration

```csharp
public IEnumerable<SearchResult> Search(Search.SearchContext context,
Search.SearchProvider provider,
int maxScore,
int patternMatchLimit);
```

## Declaration

```csharp
public IEnumerable<SearchResult> Search(string query,
Search.SearchContext context,
Search.SearchProvider provider,
int maxScore,
int patternMatchLimit);
```

## Declaration

```csharp
public IEnumerable<SearchResult> Search(string query,
int maxScore,
int patternMatchLimit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| query | Search query to look for. If if matches any of the indexed variations, a result is returned. |
| context | The search context on which the query is applied. |
| provider | The search provider that initiated the search. |
| maxScore | Maximum match score of any matched Search Result. See [SearchResult.score](Search.SearchResult-score.md). |
| patternMatchLimit | Maximum number of matched Search Results that can be returned. See [SearchResult](Search.SearchResult.md). |

### Returns

**IEnumerable<SearchResult>**
Returns a collection of Search Results matching the query.

### Description

Runs a search query in the index.

```csharp
using System.Linq;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchIndexer_Search
{
    [MenuItem("Examples/SearchIndexer/Search")]
    public static void Run()
    {
        var si = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
        si.Start();

        // Index some documents and properties
        si.AddProperty("color", "red", si.AddDocument("RGB 55"));
        si.AddProperty("color", "reddish", si.AddDocument("RGB 45"));
        si.AddProperty("color", "yellow", si.AddDocument("RGB 66"));

        si.Finish(() =>
        {
            // Search document with property color=red*
            var results = si.Search("color:red").ToList();
            Debug.Assert(results.Count == 2);
            if (results.Count > 0)
                Debug.Log(string.Join(", ", results.Select(r => $"{r.id} [{r.score}]")));
            // Dispose of the SearchIndexer when you are done with it.
            si.Dispose();
        });
    }
}
```
