---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshColliderCookingOptions.CookForFasterSimulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshColliderCookingOptions.CookForFasterSimulation.html"
source_sha256: 9693fc771e06b4411d8b4b11c63dd558ef9f169216bca5f567a88e51d57f4664
---

# [MeshColliderCookingOptions](MeshColliderCookingOptions.md).CookForFasterSimulation

## Declaration

```csharp

```

### Description

Toggle between cooking for faster simulation or faster cooking time.

When set, this runs some extra steps to guarantee the resulting mesh is optimal for run-time performance. This affects performance of the physics queries as well as contacts generation. If not set, produces the result as fast as possible. Consequently, the cooked MeshCollider might not be optimal.
