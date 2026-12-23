---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabaseRecordKey-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabaseRecordKey-ctor.html"
source_sha256: fac51372b03ebccbacc129a547f16f48ab0cfc948639303f609d0c54e4364542
---

# PropertyDatabaseRecordKey Constructor

## Declaration

```csharp
public PropertyDatabaseRecordKey(ulong documentKey,
Hash128 propertyKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentKey | A document key. |
| propertyKey | A property hash. |

### Description

Constructs a new record key.

Additional resources: [PropertyDatabaseRecordKey.documentKey](Search.PropertyDatabaseRecordKey-documentKey.md), [PropertyDatabaseRecordKey.propertyKey](Search.PropertyDatabaseRecordKey-propertyKey.md), [PropertyDatabase.CreateDocumentKey](Search.PropertyDatabase.CreateDocumentKey.md) and [PropertyDatabase.CreatePropertyHash](Search.PropertyDatabase.CreatePropertyHash.md).
