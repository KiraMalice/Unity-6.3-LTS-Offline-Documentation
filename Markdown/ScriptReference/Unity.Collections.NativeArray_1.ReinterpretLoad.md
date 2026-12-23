---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.ReinterpretLoad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.ReinterpretLoad.html"
source_sha256: 5b91b9b3408c93d9607d852942516ab56f8a1b6deebefca12b28887fd52fa132
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.md).ReinterpretLoad

## Declaration

```csharp
public U ReinterpretLoad(int sourceIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceIndex | Index in the underlying array where the load should start. |

### Returns

**U**
The loaded data.

### Description

Reinterpret and load data starting at underlying index as a different type.
