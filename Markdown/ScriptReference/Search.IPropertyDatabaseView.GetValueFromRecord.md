---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.GetValueFromRecord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.GetValueFromRecord.html"
source_sha256: 22d629590f7f0dc420dfb16a3e57e546aa0ebbd6a2ab99e6bd2ae9db2157a5d9
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).GetValueFromRecord

## Declaration

```csharp
public TValue GetValueFromRecord(Search.IPropertyDatabaseRecordValue recordValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| recordValue | A serialized record value. |

### Returns

**TValue**
The deserialized value.

### Description

Deserialize a record value into its proper type.

Additional resources: [IPropertyDatabaseView.TryLoad](Search.IPropertyDatabaseView.TryLoad.md).
