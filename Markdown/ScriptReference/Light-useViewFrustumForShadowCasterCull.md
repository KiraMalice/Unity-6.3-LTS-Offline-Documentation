---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-useViewFrustumForShadowCasterCull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-useViewFrustumForShadowCasterCull.html"
source_sha256: 41c1081671b96ce733dfb418918f8adda0f0b0445074cbec6682b56bfe2571b4
---

# [Light](Light.md).useViewFrustumForShadowCasterCull

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public bool useViewFrustumForShadowCasterCull;
```

### Description

Whether to cull shadows for this Light when the Light is outside of the view frustum.

Set this to true to calculate shadows for the Light only when it is within the view frustum, and cull shadows for this Light when it is outside the view frustum. This is the default behavior.  
  
Set this to false to calculate shadows for this Light, regardless of whether it is within the view frustum or not. This is useful if you are caching shadow maps; you can calculate shadows for a number of Lights that are not visible within the same view frustum, and continue to use the shadow map as the view changes.  
  
When you set this to false, Unity performs the same culling calculations as before but with an effectively infinite view frustum.
