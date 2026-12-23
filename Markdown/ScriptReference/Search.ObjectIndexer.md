---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ObjectIndexer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ObjectIndexer.html"
source_sha256: 5065f96396a310ae3362a09baa086de9a7e09e67af29be41a53786df43195784
---

# ObjectIndexer

class in
UnityEditor.Search

/

Inherits from:[Search.SearchIndexer](Search.SearchIndexer.md)

## Declaration

```csharp

```

### Description

A specialized [SearchIndexer](Search.SearchIndexer.md) which provides methods to index a [Unity Object](UnityEngine.Object.md) from custom indexers.

The [ObjectIndexer](Search.ObjectIndexer.md) can only be used in the context of a [CustomObjectIndexerAttribute](Search.CustomObjectIndexerAttribute.md) and therefore cannot be instanciated explicitly.

```csharp
[CustomObjectIndexer(typeof(Collider), version = 3)]
static void IndexObjectSize(CustomObjectIndexerTarget target, ObjectIndexer indexer)
{
    var collider = target.target as Collider;
    if (collider == null)
        return;

    var totalSize = CustomSelectors.ComputeColliderSize(collider);
    indexer.IndexNumber(target.documentIndex, "collidersize", totalSize);
}
```

Note that you can use all of the [SearchIndexer](Search.SearchIndexer.md) `Add*` indexing methods to add words, properties and numbers to the search index database. You can also use the following higher level functions (i.e. [IndexWord](Search.ObjectIndexer.IndexWord.md), [IndexNumber](Search.ObjectIndexer.IndexNumber.md), [IndexProperty](Search.ObjectIndexer.IndexProperty.md), [IndexWordComponents](Search.ObjectIndexer.IndexWordComponents.md) and [IndexPropertyComponents](Search.ObjectIndexer.IndexPropertyComponents.md)) to index common [Unity Object](UnityEngine.Object.md) properties.

### Public Methods

| Method | Description |
| --- | --- |
| [IndexNumber](Search.ObjectIndexer.IndexNumber.md) | Adds a key-number value pair to the index. The key won't be added with variations. |
| [IndexProperty](Search.ObjectIndexer.IndexProperty.md) | Adds a property value to the index. A property is specified with a key and a string value. |
| [IndexPropertyComponents](Search.ObjectIndexer.IndexPropertyComponents.md) | Indexes multiple variations of a property value. |
| [IndexWord](Search.ObjectIndexer.IndexWord.md) | Adds a new word coming from a specific document to the index. |
| [IndexWordComponents](Search.ObjectIndexer.IndexWordComponents.md) | Splits a word into multiple variations. |

### Inherited Members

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
