---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve.Constant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve.Constant.html"
source_sha256: 7b7f686157e8dc59479e8220420ed2cac4f61c3a23de6b1a18d4171cf839b74e
---

# [AnimationCurve](AnimationCurve.md).Constant

## Declaration

```csharp
public static AnimationCurve Constant(float timeStart,
float timeEnd,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timeStart | The start time for the constant curve. |
| timeEnd | The end time for the constant curve. |
| value | The value for the constant curve. |

### Returns

**AnimationCurve**
The constant curve created from the specified values.

### Description

Creates a constant "curve" starting at `timeStart`, ending at `timeEnd`, and set to the value `value`.
