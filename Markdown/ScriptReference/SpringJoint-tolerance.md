---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpringJoint-tolerance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpringJoint-tolerance.html"
source_sha256: 5ef01d4b0a62c6280e79994089a31b75fceffbe8b7cad6bd92d49895c722e33c
---

# [SpringJoint](SpringJoint.md).tolerance

[Switch to Manual](../Manual/class-SpringJoint.md "Go to SpringJoint Component in the Manual")

## Declaration

```csharp
public float tolerance;
```

### Description

The maximum allowed error between the current spring length and the length defined by [minDistance](SpringJoint-minDistance.md) and [maxDistance](SpringJoint-maxDistance.md).

If the tolerance is set very high the solver might not run and the spring would effectively not exist.  
  
If the tolerance is set close to zero very short spring lengths are possible, but at the increased cost of running the solver more often.
