---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetEditorCurves.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetEditorCurves.html"
source_sha256: 580901346204454c843bbca233ed9c206316e5751adf4f0e007f77d35b386cd9
---

# [AnimationUtility](AnimationUtility.md).SetEditorCurves

## Declaration

```csharp
public static void SetEditorCurves(AnimationClip clip,
EditorCurveBinding[] bindings,
AnimationCurve[] curves);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The animation clip to modify. |
| binding | The binding that defines the path and the properties of each curve. |
| curves | The curves to add. Setting curves in the array to null will remove these curves from the clip. |

### Description

Adds, modifies, or removes multiple editor float curves in an animation clip.

This method is the equivalent of calling [AnimationUtility.SetEditorCurve](AnimationUtility.SetEditorCurve.md) for each individual curve, but applies relevant post-processing operations only once.
This method is used for float curves. For object reference curves, see: [AnimationUtility.SetObjectReferenceCurves](AnimationUtility.SetObjectReferenceCurves.md).
