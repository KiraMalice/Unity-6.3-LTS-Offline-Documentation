---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowSplitData-cullingNearPlane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowSplitData-cullingNearPlane.html"
source_sha256: 4425b8c7fbec955bfc770f4dd3c9746d867549993ff0ec0426143aadc2e76e18
---

# [ShadowSplitData](Rendering.ShadowSplitData.md).cullingNearPlane

## Declaration

```csharp
public float cullingNearPlane;
```

### Description

The near plane distance that Unity uses to cull objects. Unity transforms the objects with [ShadowSplitData.cullingMatrix](Rendering.ShadowSplitData-cullingMatrix.md), and then culls the ones that are farther than the near plane distance.
