---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetObjectReferenceCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetObjectReferenceCurve.html"
source_sha256: a19383a3e4c7892a5c1ef2c81fd53b9e0a11d382916a8621b52cf4a6a01d1659
---

# [AnimationUtility](AnimationUtility.md).GetObjectReferenceCurve

## Declaration

```csharp
public static ObjectReferenceKeyframe[] GetObjectReferenceCurve(AnimationClip clip,
EditorCurveBinding binding);
```

### Returns

**ObjectReferenceKeyframe[]**
Returns an array of keyframes.

### Description

Retrieves the object reference curve that the binding points to.

Unlike float curves, object reference curves do not have additional metadata. For this reason, an array of keyframes is returned instead of a curve object.  
  
See also: [AnimationUtility.GetEditorCurve](AnimationUtility.GetEditorCurve.md).
