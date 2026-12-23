---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetObjectReferenceCurves.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetObjectReferenceCurves.html"
source_sha256: 5b186eb72d3dd8bbabe973925f43f8c0a208db168ae99e0376847f80db150431
---

# [AnimationUtility](AnimationUtility.md).SetObjectReferenceCurves

## Declaration

```csharp
public static void SetObjectReferenceCurves(AnimationClip clip,
EditorCurveBinding[] bindings,
ObjectReferenceKeyframe[][] keyframes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The animation clip to modify. |
| bindings | The bindings that define the paths and the properties of each curve. |
| keyframes | Array of Object reference arrays, one per binding. |

### Description

Adds, modifies, or removes object references curve in an animation clip.

This method is equivalent to calling [AnimationUtility.SetObjectReferenceCurve](AnimationUtility.SetObjectReferenceCurve.md) for each individual curve. This method also applies relevant post-processing operations only once.
This method modifies object reference curves. For float curves, see [AnimationUtility.SetEditorCurves](AnimationUtility.SetEditorCurves.md).
