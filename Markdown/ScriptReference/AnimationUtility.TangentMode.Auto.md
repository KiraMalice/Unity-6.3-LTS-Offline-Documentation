---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.TangentMode.Auto.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.TangentMode.Auto.html"
source_sha256: b930e00db0cfc769d75191330e20ab7dd4805c1d9a7828441fcf6983f3ce711d
---

# [AnimationUtility.TangentMode](AnimationUtility.TangentMode.md).Auto

## Declaration

```csharp

```

### Description

The tangents are automatically set to make the curve go smoothly through the key.

This was the standard tangent mode prior to Unity 5.5, however way the curve was calculated would sometimes cause the value to overshoot before reaching the proper value.  
  
In Unity 5.5 and onwards, the tangent calculations have been improved to avoid overshoots, but this legacy mode remains in the engine to allow for backward compatibility.  
  
In general you should use [AnimationUtility.TangentMode.ClampedAuto](AnimationUtility.TangentMode.ClampedAuto.md) unless you are specifically dealing with legacy assets which relied on the old behavior.
