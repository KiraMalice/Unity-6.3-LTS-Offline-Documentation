---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabaseRecordKey-documentKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabaseRecordKey-documentKey.html"
source_sha256: 01f9063861ad3704644f4b83e11bc1c98bfc8f1ce2e4f0f4ea89dfac74c95634
---

# [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md).documentKey

## Declaration

```csharp
public ulong documentKey;
```

### Description

The key of the document owning the property.

A document key is useful when you store multiple properties of an asset or game object, and want to invalidate them all when it is modified.  
  
Additional resources: [PropertyDatabase.CreateDocumentKey](Search.PropertyDatabase.CreateDocumentKey.md) and [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md).
