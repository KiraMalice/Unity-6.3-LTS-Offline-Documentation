---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve.Linear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve.Linear.html"
source_sha256: 4c81812b1aabadacb8dbf613af1893a19b9ab1d04290f28aa8e5c8754da09d95
---

# [AnimationCurve](AnimationCurve.md).Linear

## Declaration

```csharp
public static AnimationCurve Linear(float timeStart,
float valueStart,
float timeEnd,
float valueEnd);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeStart | The start time for the linear curve. |
| valueStart | The start value for the linear curve. |
| timeEnd | The end time for the linear curve. |
| valueEnd | The end value for the linear curve. |

### Returns

**AnimationCurve**
The linear curve created from the specified values.

### Description

A straight Line starting at `timeStart`, `valueStart` and ending at `timeEnd`, `valueEnd`.
