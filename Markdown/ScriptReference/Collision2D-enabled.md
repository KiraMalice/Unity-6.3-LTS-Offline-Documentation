---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collision2D-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collision2D-enabled.html"
source_sha256: c33c93d2d4af6eaebf252289869f387c45f7685e697a7792a98e40418f908ff0
---

# [Collision2D](Collision2D.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Indicates whether the collision response or reaction is enabled or disabled.

Certain features can disable collision responses which means you still get the collision callback but no response or reaction happens. For example, two boxes going through each other without any visible reaction. The platform effector is one such feature that can disable a collision response.  
  
Additional resources: [ContactPoint2D.enabled](ContactPoint2D-enabled.md).
