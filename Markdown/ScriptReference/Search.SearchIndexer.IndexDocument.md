---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchIndexer.IndexDocument.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchIndexer.IndexDocument.html"
source_sha256: 6a41460044685b1d2b6d6bd007807ffbaa12a72cd69e3a94d6281fe93589003f
---

# [SearchIndexer](Search.SearchIndexer.md).IndexDocument

## Declaration

```csharp
public void IndexDocument(string document,
bool checkIfDocumentExists);
```

### Parameters

| Parameter | Description |
| --- | --- |
| document | Path of the document to index. |
| checkIfDocumentExists | Verifies if the document exists. |

### Description

Function to override in a concrete SearchIndexer to index the content of a document.
