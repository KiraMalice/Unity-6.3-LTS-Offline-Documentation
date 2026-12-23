---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer-ctor.html"
source_sha256: f4fa508c6c17ab161e0a825b44f4f4669110fb14d6a6441868a5cd4c443d98fe
---

# SearchIndexer Constructor

## Declaration

```csharp
public SearchIndexer(string name,
string filePath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the indexer. |
| filePath | Path of the indexer on disk. |

### Description

Creates a new SearchIndexer.

```csharp
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchIndexer
{
    [MenuItem("Examples/SearchIndexer/Class")]
    public static void Run()
    {
        // Create a search indexer saved in the project temp folder
        using var searchIndexer = new SearchIndexer("SearchIndexerExample", FileUtil.GetUniqueTempPathInProject());

        // Indicate that searchIndexer is about to index documents
        searchIndexer.Start();

        // Add some documents
        var unityDocumentIndex = searchIndexer.AddDocument("Unity Technologies");

        // Index some words
        var baseScore = 42;
        searchIndexer.AddWord("unity", baseScore, unityDocumentIndex);
        searchIndexer.AddWord("is", baseScore, unityDocumentIndex);
        searchIndexer.AddWord("awesome", baseScore, unityDocumentIndex);

        // Indicate that searchIndexer is finished indexing documents and is ready to search.
        searchIndexer.Finish();

        // Wait for the indexation to finish.
        while (!searchIndexer.IsReady())
            ;

        // Search the index
        foreach (var result in searchIndexer.Search("uni"))
            Debug.Log($"Found document [{result.index}] {result.id} ({result.score})");
    }
}
```

---

## Declaration

```csharp
Obsolete 


public SearchIndexer();
```

## Declaration

```csharp
Obsolete 


public SearchIndexer(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the indexer. |

### Description

Creates a new default SearchIndexer.
