---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchDocument.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchDocument.html"
source_sha256: 6210733930a33e4f5d01dac35b190bd0846f68362867402cdfeaa5d3c69ded81
---

# SearchDocument

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Represents a searchable document that has been indexed.

### Properties

| Property | Description |
| --- | --- |
| [id](Search.SearchDocument-id.md) | Document unique ID in the search index. |
| [name](Search.SearchDocument-name.md) | Readable name of the document. |
| [score](Search.SearchDocument-score.md) | Document base relevance score. |
| [source](Search.SearchDocument-source.md) | Original source from which the document was indexed. The source is usually the container asset, i.e. prefab, Unity scene or the imported asset itself. |
| [valid](Search.SearchDocument-valid.md) | If true the document is considered valid. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchDocument](Search.SearchDocument-ctor.md) | Create a new SearchDocument. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](Search.SearchDocument.CompareTo.md) | Compare this document against another document. |
| [Equals](Search.SearchDocument.Equals.md) | Compare this document against another document. |
| [ToString](Search.SearchDocument.ToString.md) | Returns the document ID string. |
