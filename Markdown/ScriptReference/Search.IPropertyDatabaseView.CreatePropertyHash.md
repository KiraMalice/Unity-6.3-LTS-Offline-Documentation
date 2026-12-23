---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseView.CreatePropertyHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseView.CreatePropertyHash.html"
source_sha256: 918355f9cbf2fa7ee4a48f710a1669a5f931d097cadcb418e02d957deaef5730
---

# [IPropertyDatabaseView](Search.IPropertyDatabaseView.md).CreatePropertyHash

## Declaration

```csharp
public Hash128 CreatePropertyHash(string propertyPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyPath | The path or name of a property. |

### Returns

**Hash128**
The computed property hash.

### Description

Creates a property hash from a property path.

Additional resources: [IPropertyDatabaseView.CreateRecordKey](Search.IPropertyDatabaseView.CreateRecordKey.md) and [IPropertyDatabaseView.Store](Search.IPropertyDatabaseView.Store.md).
