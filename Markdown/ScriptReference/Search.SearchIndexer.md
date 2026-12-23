---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.html"
source_sha256: 21f42f46fa814dca99c5cc795fd4863a8a2da99d083e20de54542d35273e2a8c
---

# SearchIndexer

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Base class for a document Indexer which provides methods for retrieving a document given a specific pattern in roughly log(n). This allows you to search a large index more quickly.

This class contains resources that must be disposed when it is no longer needed. See [Dispose](Search.SearchIndexer.Dispose.md).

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

### Properties

| Property | Description |
| --- | --- |
| [documentCount](Search.SearchIndexer-documentCount.md) | Returns the number of documents in the index. |
| [keywordCount](Search.SearchIndexer-keywordCount.md) | Returns the number keywords in the index. |
| [minQueryLength](Search.SearchIndexer-minQueryLength.md) | Minimal length of a query. By default it is 1 character. |
| [minWordIndexationLength](Search.SearchIndexer-minWordIndexationLength.md) | Minimal indexed word size. Default is 2. |
| [name](Search.SearchIndexer-name.md) | Name of the index. Generally this name is set by a user from SearchDatabase.Settings. |
| [resolveDocumentHandler](Search.SearchIndexer-resolveDocumentHandler.md) | Handler used to resolve a document ID to some other data string. |
| [skipEntryHandler](Search.SearchIndexer-skipEntryHandler.md) | Handler used to skip entries. |
| [timestamp](Search.SearchIndexer-timestamp.md) | Indicates when the search index was last modified. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchIndexer](Search.SearchIndexer-ctor.md) | Creates a new SearchIndexer. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddDocument](Search.SearchIndexer.AddDocument.md) | Adds a new document to be indexed. |
| [AddNumber](Search.SearchIndexer.AddNumber.md) | Adds a key-number value pair to the index. The key won't be added with variations. |
| [AddProperty](Search.SearchIndexer.AddProperty.md) | Adds a property value to the index. A property is specified with a key and a string value. The value will be stored with multiple variations. |
| [AddWord](Search.SearchIndexer.AddWord.md) | Adds a new word coming from a document to the index. The word is added with multiple variations allowing partial search. |
| [Dispose](Search.SearchIndexer.Dispose.md) | Dispose of the SearchIndexer. |
| [Finish](Search.SearchIndexer.Finish.md) | Finalizes the current index, sorting and compiling of all the indexes. |
| [GetDocument](Search.SearchIndexer.GetDocument.md) | Returns a search document by its index. |
| [GetMetaInfo](Search.SearchIndexer.GetMetaInfo.md) | Get metadata of a specific document. |
| [IndexDocument](Search.SearchIndexer.IndexDocument.md) | Function to override in a concrete SearchIndexer to index the content of a document. |
| [IsReady](Search.SearchIndexer.IsReady.md) | Indicates if the index is fully built, up to date, and ready for search. |
| [Merge](Search.SearchIndexer.Merge.md) | Merge a search index content into the current index. |
| [Search](Search.SearchIndexer.Search.md) | Runs a search query in the index. |
| [SetMetaInfo](Search.SearchIndexer.SetMetaInfo.md) | Set arbiraty metadata on a specific document. |
| [SkipEntry](Search.SearchIndexer.SkipEntry.md) | Called when the index is built to see if a specified document needs to be indexed. See SearchIndexer.skipEntryHandler. |
| [Start](Search.SearchIndexer.Start.md) | Starts indexing entries. |
