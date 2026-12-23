---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint2D-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint2D-enabled.html"
source_sha256: e066b41ae678b9cb8c277da45cd608d421f77c9c72baa667104a1725421b3c7d
---

# [ContactPoint2D](ContactPoint2D.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Indicates whether the collision response or reaction is enabled or disabled.

Certain features can disable collision responses which means you still get the collision callback but no response or reaction happens. For example, two boxes going through each other without any visible reaction. The platform effector is one such feature that can disable a collision response.  
  
Additional resources: [Collision2D.enabled](Collision2D-enabled.md)
