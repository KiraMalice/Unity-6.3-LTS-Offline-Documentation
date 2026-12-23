---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetAllCurves.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetAllCurves.html"
source_sha256: 30c969005f58bad891925645aa191258e61fea8ad86535cf37ef9ffdc8679926
---

**Method group is Obsolete**

# [AnimationUtility](AnimationUtility.md).GetAllCurves

## Declaration

```csharp
Obsolete 


public static AnimationClipCurveData[] GetAllCurves(AnimationClip clip);
```

## Declaration

```csharp
Obsolete 


public static AnimationClipCurveData[] GetAllCurves(AnimationClip clip,
bool includeCurveData = true);
```

### Description

Retrieves all curves from a specific animation clip.

If `includeCurveData` is false, all retrieved animation curves are returned as null. Set `includeCurveData` to false to retrieve the list of curves, their types, and names.
