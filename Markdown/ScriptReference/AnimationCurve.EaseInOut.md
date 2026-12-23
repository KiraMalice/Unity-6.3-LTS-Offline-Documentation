---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve.EaseInOut.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve.EaseInOut.html"
source_sha256: 2618ffcb7e8b554ef9a3e7f53ba905ea7c70f2560103205be3ac14aa998091ac
---

# [AnimationCurve](AnimationCurve.md).EaseInOut

## Declaration

```csharp
public static AnimationCurve EaseInOut(float timeStart,
float valueStart,
float timeEnd,
float valueEnd);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeStart | The start time for the ease curve. |
| valueStart | The start value for the ease curve. |
| timeEnd | The end time for the ease curve. |
| valueEnd | The end value for the ease curve. |

### Returns

**AnimationCurve**
The ease-in and out curve generated from the specified values.

### Description

Creates an ease-in and out curve starting at `timeStart`, `valueStart` and ending at `timeEnd`, `valueEnd`.
