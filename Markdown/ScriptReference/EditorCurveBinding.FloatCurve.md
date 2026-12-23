---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorCurveBinding.FloatCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorCurveBinding.FloatCurve.html"
source_sha256: f8f0450865e526cec4006a21c553b6b9f13304b4b7274c21111ab11cab10d958
---

# [EditorCurveBinding](EditorCurveBinding.md).FloatCurve

## Declaration

```csharp
public static EditorCurveBinding FloatCurve(string inPath,
Type inType,
string inPropertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inPath | The transform path to the object to animate. |
| inType | The type of the object to animate. |
| inPropertyName | The name of the property to animate on the object. |

### Returns

**EditorCurveBinding**
The new [EditorCurveBinding](EditorCurveBinding.md).

### Description

Creates a preconfigured binding for a float curve.

Use float curves for any property that can be interpolated. For example, use [EditorCurveBinding.FloatCurve](EditorCurveBinding.FloatCurve.md) for floats, booleans and integers.
