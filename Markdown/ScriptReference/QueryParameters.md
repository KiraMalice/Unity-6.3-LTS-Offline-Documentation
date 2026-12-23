---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QueryParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QueryParameters.html"
source_sha256: 5cc173c005d132226c053f50a846b92f89f942ae64ec8c3b4723de6ec2deeb15
---

# QueryParameters

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Creates a struct to set up parameters for batch queries: [RaycastCommand](RaycastCommand.md), [BoxcastCommand](BoxcastCommand.md), [CapsulecastCommand](CapsulecastCommand.md), [SpherecastCommand](SpherecastCommand.md).

Use this struct to configure hit flags and layer mask. This supports hit triggers, hit backfaces and hit multiple Mesh faces.  
  
Note: Only RaycastCommand supports hitting multiple Mesh faces.

### Static Properties

| Property | Description |
| --- | --- |
| [Default](QueryParameters.Default.md) | Create a default QueryParameters struct. |

### Properties

| Property | Description |
| --- | --- |
| [hitBackfaces](QueryParameters-hitBackfaces.md) | Whether physics queries should hit back-face triangles. |
| [hitMultipleFaces](QueryParameters-hitMultipleFaces.md) | Whether raycast batch query should hit multiple faces. |
| [hitTriggers](QueryParameters-hitTriggers.md) | Whether queries hit Triggers by default. |
| [layerMask](QueryParameters-layerMask.md) | A LayerMask that is used to selectively filter which colliders are considered when casting a ray. |

### Constructors

| Constructor | Description |
| --- | --- |
| [QueryParameters](QueryParameters-ctor.md) | Struct used to set up parameters for queries: RaycastCommand, BoxcastCommand, CapsulecastCommand, SpherecastCommand. |
