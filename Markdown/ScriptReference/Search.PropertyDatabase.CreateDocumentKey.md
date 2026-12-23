---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.CreateDocumentKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.CreateDocumentKey.html"
source_sha256: 1080aea263287fff511d3fa918a8ceb0561236386152e92cfe0124477bf0c432
---

# [PropertyDatabase](Search.PropertyDatabase.md).CreateDocumentKey

## Declaration

```csharp
public static ulong CreateDocumentKey(string documentId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentId | A document identifier. |

### Returns

**ulong**
The document key.

### Description

Creates a document key from a document identifier.

Additional resources: [PropertyDatabase.CreateRecordKey](Search.PropertyDatabase.CreateRecordKey.md), [PropertyDatabase.Store](Search.PropertyDatabase.Store.md), [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md) and [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md).
