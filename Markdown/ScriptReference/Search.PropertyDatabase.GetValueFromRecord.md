---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.GetValueFromRecord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.GetValueFromRecord.html"
source_sha256: 33ae637e104ff72a79eac6fab6604358c933aa55428b03a7318d42a3e47ddc7f
---

# [PropertyDatabase](Search.PropertyDatabase.md).GetValueFromRecord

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

Additional resources: [PropertyDatabase.TryLoad](Search.PropertyDatabase.TryLoad.md).
