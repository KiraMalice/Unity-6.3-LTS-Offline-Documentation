---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IntegerTime.DiscreteTimeTimeExtensions.Select.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IntegerTime.DiscreteTimeTimeExtensions.Select.html"
source_sha256: 49601d015fa0569d917c2179d06a9ef080244783da5deb115b9037d842734cdb
---

# [DiscreteTimeTimeExtensions](Unity.IntegerTime.DiscreteTimeTimeExtensions.md).Select

## Declaration

```csharp
public static Unity.IntegerTime.DiscreteTime Select(Unity.IntegerTime.DiscreteTime a,
Unity.IntegerTime.DiscreteTime b,
bool c);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The return value for the true path. |
| b | The return value for the false path. |
| c | The return value selector. |

### Returns

**DiscreteTime**
Returns b if c is true, a otherwise.

### Description

Returns b if c is true, a otherwise.
