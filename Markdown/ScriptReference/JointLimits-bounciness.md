---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointLimits-bounciness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointLimits-bounciness.html"
source_sha256: 972187385ae4dc9fbf625ddad3a1a6b4d0e9765c349414e5f2b8d2fb9271091c
---

# [JointLimits](JointLimits.md).bounciness

## Declaration

```csharp
public float bounciness;
```

### Description

Determines the size of the bounce when the joint hits it's limit. Also known as restitution.

Additional resources: [bounceMinVelocity](JointLimits-bounceMinVelocity.md).  
  
The **size** of the new velocity after the bounce will be determined as:
  
`newVelocity = currentVelocity * bounciness`.  
  
When opening an old project using the deprecated `maxBounce` and `minBounce` the new `bounciness` will be chosen as the maximum `maxBounce` and `minBounce`.
