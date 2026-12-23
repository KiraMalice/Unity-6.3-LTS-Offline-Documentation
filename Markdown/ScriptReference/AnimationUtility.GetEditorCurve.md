---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetEditorCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetEditorCurve.html"
source_sha256: 810e4e036d15f557001ee0426957ff721eff62eeee7f18e20c976f54ed9c0535
---

# [AnimationUtility](AnimationUtility.md).GetEditorCurve

## Declaration

```csharp
Obsolete 


public static AnimationCurve GetEditorCurve(AnimationClip clip,
string relativePath,
Type type,
string propertyName);
```

## Declaration

```csharp
public static AnimationCurve GetEditorCurve(AnimationClip clip,
EditorCurveBinding binding);
```

### Description

Retrieves the float curve that the binding points to.

Unity internally combines position curves, scale curves, and rotation curves. When curves are combined, keyframes are set at the union of all keyframes points. In the Editor AnimationClip, you can specify special editor curves that are not combined and allows the user to edit curves in a more intuitive way.  
  
See also: [AnimationUtility.GetObjectReferenceCurve](AnimationUtility.GetObjectReferenceCurve.md).
