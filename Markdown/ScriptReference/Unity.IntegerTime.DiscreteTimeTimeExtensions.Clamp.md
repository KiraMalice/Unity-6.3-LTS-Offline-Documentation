---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IntegerTime.DiscreteTimeTimeExtensions.Clamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IntegerTime.DiscreteTimeTimeExtensions.Clamp.html"
source_sha256: 9d213a53c0c2f062375e221bc9c8e512652411295239218cdc833af472d313ed
---

# [DiscreteTimeTimeExtensions](Unity.IntegerTime.DiscreteTimeTimeExtensions.md).Clamp

## Declaration

```csharp
public static Unity.IntegerTime.DiscreteTime Clamp(Unity.IntegerTime.DiscreteTime x,
Unity.IntegerTime.DiscreteTime a,
Unity.IntegerTime.DiscreteTime b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The input value. |
| a | The lower bound. |
| b | The upper bound. |

### Returns

**DiscreteTime**
The clamped value.

### Description

Clamps the value x into the interval [a, b].
