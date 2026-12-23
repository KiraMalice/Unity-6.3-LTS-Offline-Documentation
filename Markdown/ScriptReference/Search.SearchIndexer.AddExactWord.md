---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.AddExactWord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.AddExactWord.html"
source_sha256: 3376a36cc982c467f8bcde74e815a136936311190379670010750110d34c197a
---

**Method group is Obsolete**

# [SearchIndexer](Search.SearchIndexer.md).AddExactWord

## Declaration

```csharp
Obsolete 


public void AddExactWord(string word,
int score,
int documentIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| word | Word to add to the index. |
| score | Relevance score of the word. |
| documentIndex | Document where the indexed word was found. |

### Description

Adds a new word coming from a document to the index. The word is added with multiple variations allowing partial search.

```csharp
using System.Linq;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchIndexer_AddExactWord
{
    [MenuItem("Examples/SearchIndexer/AddExactWord")]
    public static void Run()
    {
        using var si = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());
        si.Start();
        var di = si.AddDocument("document1");

        // AddExactWord is used to add exact word match on queries using !"exact_match"
        si.AddExactWord("unity2020", score: 0, di);

        si.Finish(new string[0]);
        Debug.Assert(si.Search("!\"unity2020\"").Count() == 1, "No result found");
    }
}
```
