---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.CreateDocumentKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.CreateDocumentKey.html"
source_sha256: 9c3c59a6a2a2601ebd04d798e5dd0f4f542bdf096d5c7ea6a2e2a3fa9c3f4a88
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).CreateDocumentKey

## Declaration

```csharp
public ulong CreateDocumentKey(string documentId);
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

Additional resources: [IPropertyDatabaseView.CreateRecordKey](Search.IPropertyDatabaseView.CreateRecordKey.md), [IPropertyDatabaseView.Store](Search.IPropertyDatabaseView.Store.md), [IPropertyDatabaseView.TryLoad](Search.IPropertyDatabaseView.TryLoad.md) and [IPropertyDatabaseView.Invalidate](Search.IPropertyDatabaseView.Invalidate.md).
