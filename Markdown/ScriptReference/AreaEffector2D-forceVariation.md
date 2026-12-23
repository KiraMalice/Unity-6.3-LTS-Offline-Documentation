---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AreaEffector2D-forceVariation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AreaEffector2D-forceVariation.html"
source_sha256: b8374280f3a3a7a85702b0b63d02f8321d8edbcfb9d77e0fa915d7fe1914c5d3
---

# [AreaEffector2D](AreaEffector2D.md).forceVariation

## Declaration

```csharp
public float forceVariation;
```

### Description

The variation of the magnitude of the force to be applied.

A random value between 0 and `forceVariation` is used and added to the force magnitude. The `forceVariation` can be negative to randomly reduce the force magnitude.  
  
Additional resources: [forceMagnitude](AreaEffector2D-forceMagnitude.md).
