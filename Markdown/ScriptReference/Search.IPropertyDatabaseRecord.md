---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseRecord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseRecord.html"
source_sha256: 0d2a7f647cb1bf409dc306b45f4ba75434398532c201b28cf8c2171f8a151793
---

# IPropertyDatabaseRecord

interface in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Interface of a record that is stored in the [PropertyDatabase](Search.PropertyDatabase.md).

A record is the actual block of data that is stored in the [PropertyDatabase](Search.PropertyDatabase.md). A record is composed of a key, which describes what is stored and is used to sort the records for faster retrieval, and the value.

### Properties

| Property | Description |
| --- | --- |
| [key](Search.IPropertyDatabaseRecord-key.md) | The key of the record. |
| [validRecord](Search.IPropertyDatabaseRecord-validRecord.md) | Boolean indicating if the record is valid. |
| [value](Search.IPropertyDatabaseRecord-value.md) | The value of the record. |
