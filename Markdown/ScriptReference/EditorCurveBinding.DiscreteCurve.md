---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorCurveBinding.DiscreteCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorCurveBinding.DiscreteCurve.html"
source_sha256: 296e2d51d96930377654886bd62c1783988e3efb0ff1ca07230bdbd6cd2c98f9
---

# [EditorCurveBinding](EditorCurveBinding.md).DiscreteCurve

## Declaration

```csharp
public static EditorCurveBinding DiscreteCurve(string inPath,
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

Creates a preconfigured binding for a curve where values should not be interpolated.

Use discrete curves for properties with discontinuous values, or for values that should not be interpolated. For example, use [EditorCurveBinding.DiscreteCurve](EditorCurveBinding.DiscreteCurve.md) for enums or hashes.
Discrete curves only support properties of type Int (with the DiscreteEvaluation attribute) or Enum. If you attempt to bind discrete curves to other types, a warning will be logged and a
The default interpolated float curve binding. Refer to [EditorCurveBinding.FloatCurve](EditorCurveBinding.FloatCurve.md).
