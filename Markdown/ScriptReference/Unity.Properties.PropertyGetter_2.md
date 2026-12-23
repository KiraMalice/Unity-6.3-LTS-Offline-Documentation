---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyGetter_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyGetter_2.html"
source_sha256: b70bd119d0dc4928123a91d2accceb0bc01f95c713485a18e0e8a41a80fd755c
---

# PropertyGetter<T0,T1>

## Declaration

```csharp
public delegate TValue PropertyGetter<T0,T1>(ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| container | The container which holds the data. |

### Description

Represents the method that will handle getting a `TValue` type for a specified .
