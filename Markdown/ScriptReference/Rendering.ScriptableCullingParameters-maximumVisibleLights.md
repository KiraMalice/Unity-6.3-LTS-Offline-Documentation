---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters-maximumVisibleLights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters-maximumVisibleLights.html"
source_sha256: 7d94d743cb97959f9d5950c2e072a91cd3aa3bd0ef37652c3bd6d0a3bb4ac396
---

# [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md).maximumVisibleLights

## Declaration

```csharp
public int maximumVisibleLights;
```

### Description

This parameter controls how many visible lights are allowed.

Default is set to unlimited (-1).  
  
 If this parameter has a value other than -1, Unity does not render lights in excess of that value.  
  
 Unity avoids culling lights that contribute significantly to the lighting result. When there are more lights in the Scene than allowed by this parameter, Unity renders Directional lights first, then the lights closest to the camera, proceeding away from the camera until it reaches the light limit.
