---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetObjectReferenceCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetObjectReferenceCurve.html"
source_sha256: abff0e9f72bcdaa753d03a405b5d69714227aa9f5c99f4be00b3e093fe25077b
---

# [AnimationUtility](AnimationUtility.md).SetObjectReferenceCurve

## Declaration

```csharp
public static void SetObjectReferenceCurve(AnimationClip clip,
EditorCurveBinding binding,
ObjectReferenceKeyframe[] keyframes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The animation clip to modify. |
| binding | The bindings that define the paths and the properties of each curve. |
| keyframes | Array of Object reference values over time. Setting this to null will remove the curve. |

### Description

Adds, modifies, or removes an object reference curve in an animation clip.

Unity has two types of animation: float curve and object reference curve. A float curve is a classic curve that animates a float property over time. An object reference curve is a construct that animates an object reference property over time.  
  
This method modifies object reference curves. For float curves, see [AnimationUtility.SetEditorCurve](AnimationUtility.SetEditorCurve.md).
