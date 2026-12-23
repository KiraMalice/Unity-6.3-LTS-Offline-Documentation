---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbes.GetInterpolatedProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbes.GetInterpolatedProbe.html"
source_sha256: 4cefa092df58565fe4b888128d50249234df8352c643ef81d5518cc5fadb473c
---

# [LightProbes](LightProbes.md).GetInterpolatedProbe

## Declaration

```csharp
public static void GetInterpolatedProbe(Vector3 position,
Renderer renderer,
out Rendering.SphericalHarmonicsL2 probe);
```

### Description

Returns an interpolated probe for the given position for both real-time and baked light probes combined.

Renderer is only needed to speed up the search for the current tetrahedron, as it caches the index of the tetrahedron it was in the last frame.
