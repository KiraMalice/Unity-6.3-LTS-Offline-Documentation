---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-parentAnchorPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-parentAnchorPosition.html"
source_sha256: 90e4a37427d26b9301cca1d0a9b1125af1852b768967d27c12034345b68fc816
---

# [ArticulationBody](ArticulationBody.md).parentAnchorPosition

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public Vector3 parentAnchorPosition;
```

### Description

Position of the anchor relative to this body's parent.

Defined in the space of the parent articulation body, not in the space of the parent transform, as there can be multiple transform nodes in the hierarchy between two articulation bodies.
  
Unit of measurement - meters (m, m, m).
