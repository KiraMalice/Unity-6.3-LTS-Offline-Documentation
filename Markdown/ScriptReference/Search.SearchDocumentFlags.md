---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchDocumentFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchDocumentFlags.html"
source_sha256: bd266f6ac3cf7817adfac607c8afa3c2dfa8ec753fe0cf46cdec9003e4995209
---

# SearchDocumentFlags

enumeration

## Declaration

```csharp

```

### Description

Search document flags are used by the indexing system to provide additional information of an indexed document, like its source.

### Properties

| Property | Description |
| --- | --- |
| [None](Search.SearchDocumentFlags.None.md) | Indicates no particular flags. |
| [Asset](Search.SearchDocumentFlags.Asset.md) | Indicates that the indexed document is an asset. So it should have a valid asset path. |
| [Object](Search.SearchDocumentFlags.Object.md) | Indicates that the search document was indexed from an object such as a prefab or a scene. |
| [Nested](Search.SearchDocumentFlags.Nested.md) | Indicates that the search document is an nested object. |
| [Grouped](Search.SearchDocumentFlags.Grouped.md) | Indicates that the indexed document was grouped in another asset provider. |
| [Resources](Search.SearchDocumentFlags.Resources.md) | Indicates that the document was indexed from a resource bundle. |
