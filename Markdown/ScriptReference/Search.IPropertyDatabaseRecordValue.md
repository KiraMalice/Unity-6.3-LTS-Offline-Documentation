---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseRecordValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseRecordValue.html"
source_sha256: dcbc1fc2a14289b88573baefdacc97677434e23c58c42b1849c8da71bc140461
---

# IPropertyDatabaseRecordValue

interface in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Interface of a record value.

A record value contains the property value that is stored in the record. If the data is serializable (see [PropertyDatabase.IsPersistedType](Search.PropertyDatabase.IsPersistedType.md)), the record value contains the serialized data, otherwise it contains the C# object. To get the actual data from the record value, you need to use [PropertyDatabase.GetObjectFromRecordValue](Search.PropertyDatabase.GetObjectFromRecordValue.md) or [IPropertyDatabaseView.GetObjectFromRecordValue](Search.IPropertyDatabaseView.GetObjectFromRecordValue.md).  
  
Additional resources: [IPropertyDatabaseRecord](Search.IPropertyDatabaseRecord.md)

### Properties

| Property | Description |
| --- | --- |
| [type](Search.IPropertyDatabaseRecordValue-type.md) | The type of record value. |
