---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchResult.html"
source_sha256: a7b910f764ad7b8e197d5edb16ac7039be126e4bca3713c9093ecd44c5d203e5
---

# SearchResult

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Contains a SearchItem that was retrieved from a query.

### Static Properties

| Property | Description |
| --- | --- |
| [nil](Search.SearchResult-nil.md) | Represents a null search result. |

### Properties

| Property | Description |
| --- | --- |
| [id](Search.SearchResult-id.md) | ID of the document containing that result. |
| [index](Search.SearchResult-index.md) | Index of the document containing that result. |
| [score](Search.SearchResult-score.md) | Relavance score of the result. A lower score indicates it is a more relevant result. |
| [valid](Search.SearchResult-valid.md) | Checks if a search result is valid. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchResult](Search.SearchResult-ctor.md) | Creates a new SearchResult. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](Search.SearchResult.CompareTo.md) | Compares Search Results using their index values. |
| [Equals](Search.SearchResult.Equals.md) | Compare Search Result using their index values. |
| [GetHashCode](Search.SearchResult.GetHashCode.md) | Computes the hash code for this SearchResult from its index property. |
