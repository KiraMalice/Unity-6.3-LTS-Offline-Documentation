---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-errorState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-errorState.html"
source_sha256: ab2388331ffc8393330673fbb554e0c6eb33d8d6b948db7f0bc69e49079bb93d
---

# [Collider2D](Collider2D.md).errorState

## Declaration

```csharp
public ColliderErrorState2D errorState;
```

### Description

The error state that indicates the state of the physics shapes the 2D Collider tried to create. (Read Only)

The 2D Collider can sometimes encounter an issue when creating the physics shapes which it represents. This can either be that some of the physics shapes were not able to be created or in the worst case, none of them could be created.  
  
The 2D Collider may not be able to create an underlying physics shape due to the physics engine's constraints on physics shapes, such as the vertices must not be too close or collinear; or that the total physics shape area must not be too small.  
  
Additional resources: [ColliderErrorState2D](ColliderErrorState2D.md).
