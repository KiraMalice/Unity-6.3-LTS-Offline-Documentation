---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PointEffector2D-forceVariation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PointEffector2D-forceVariation.html"
source_sha256: 03bb45e9285c00be6d307407fa3d9bdabc7b489edb62651c69e57a9b2ef60512
---

# [PointEffector2D](PointEffector2D.md).forceVariation

## Declaration

```csharp
public float forceVariation;
```

### Description

The variation of the magnitude of the force to be applied.

A random value between 0 and `forceVariation` is used and added to the force magnitude. The `forceVariation` can be negative to randomly reduce the force magnitude.  
  
Additional resources: [forceMagnitude](PointEffector2D-forceMagnitude.md).
