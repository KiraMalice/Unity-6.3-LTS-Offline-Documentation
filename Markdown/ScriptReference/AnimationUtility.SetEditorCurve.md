---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetEditorCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetEditorCurve.html"
source_sha256: bcb05925f608c1072ee4ef7a884175a8a7750cd0f0350e96a108d2a178ec6a3c
---

# [AnimationUtility](AnimationUtility.md).SetEditorCurve

## Declaration

```csharp
public static void SetEditorCurve(AnimationClip clip,
EditorCurveBinding binding,
AnimationCurve curve);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The animation clip to modify. |
| binding | The binding that defines the path and the properties of the curve. |
| curve | The curve to add. Set to null to remove the curve. |

### Description

Adds, modifies, or removes an editor float curve in an animation clip.

Unity internally combines position curves, scale curves, and rotation curves. When curves are combined, keyframes are set at the union of all keyframes points. In the Editor AnimationClip, you can specify special editor curves that are not combined and allows the user to edit curves in a more intuitive way.  
  
Unity has two types of animation: float curve and object reference curve. A float curve is a classic curve that animates a float property over time. An object reference curve is a construct that animates an object reference property over time.  
  
This method is used for float curves. For object reference curves, see: [AnimationUtility.SetObjectReferenceCurve](AnimationUtility.SetObjectReferenceCurve.md).
