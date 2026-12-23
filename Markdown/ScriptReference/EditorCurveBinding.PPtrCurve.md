---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorCurveBinding.PPtrCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorCurveBinding.PPtrCurve.html"
source_sha256: 96d02736c93b4d5edcbb7aafc386847de17b4c04f253cb71740bc4e151b0714f
---

# [EditorCurveBinding](EditorCurveBinding.md).PPtrCurve

## Declaration

```csharp
public static EditorCurveBinding PPtrCurve(string inPath,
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

Creates a preconfigured binding for a curve that points to an Object.

Use PPtr curves for curves that manipulate references to Objects. For example, use [EditorCurveBinding.PPtrCurve](EditorCurveBinding.PPtrCurve.md) for [Material](Material.md) curves or [Sprite](Sprite.md) curves.
