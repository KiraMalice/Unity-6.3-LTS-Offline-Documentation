---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.CreatePropertyHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.CreatePropertyHash.html"
source_sha256: cd02a9efadd7a371abd681f2cd695d7ca38d94f4d183a1d397ca426b4b52b257
---

# [PropertyDatabase](Search.PropertyDatabase.md).CreatePropertyHash

## Declaration

```csharp
public static Hash128 CreatePropertyHash(string propertyPath);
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

Additional resources: [PropertyDatabase.CreateRecordKey](Search.PropertyDatabase.CreateRecordKey.md) and [PropertyDatabase.Store](Search.PropertyDatabase.Store.md).
