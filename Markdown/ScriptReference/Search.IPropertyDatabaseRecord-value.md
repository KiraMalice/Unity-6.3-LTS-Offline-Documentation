---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseRecord-value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseRecord-value.html"
source_sha256: 7800d9036d7c29d97a44ef4b1659bffd5145c8c0b8d9f1ebcf66869728053e8a
---

# [IPropertyDatabaseRecord](Search.IPropertyDatabaseRecord.md).value

## Declaration

```csharp
public Search.IPropertyDatabaseRecordValue value;
```

### Description

The value of the record.

If the data is serializable (see [PropertyDatabase.IsPersistedType](Search.PropertyDatabase.IsPersistedType.md)), the record value contains the serialized data and the record can be stored on disk, otherwise it contains the C# object and the record is kept in memory.  
  
Additional resources: [IPropertyDatabaseRecordValue](Search.IPropertyDatabaseRecordValue.md)
