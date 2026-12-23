---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit.html"
source_sha256: 2db8de9a384cb9854d6f0343855177ac68c9c5b27bd29bc9bf5e3eb10d43ef1a
---

# RaycastHit

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

Structure used to get information back from a raycast.

Additional resources: [Physics.Raycast](Physics.Raycast.md), [Physics.Linecast](Physics.Linecast.md), [Physics.RaycastAll](Physics.RaycastAll.md).

### Properties

| Property | Description |
| --- | --- |
| [articulationBody](RaycastHit-articulationBody.md) | The ArticulationBody of the collider that was hit. If the collider is not attached to an articulation body then it is null. |
| [barycentricCoordinate](RaycastHit-barycentricCoordinate.md) | The barycentric coordinate of the triangle we hit. |
| [collider](RaycastHit-collider.md) | The Collider that was hit. |
| [colliderEntityId](RaycastHit-colliderEntityId.md) | EntityId of the Collider that was hit. |
| [distance](RaycastHit-distance.md) | The distance from the ray's origin to the impact point. |
| [lightmapCoord](RaycastHit-lightmapCoord.md) | The uv lightmap coordinate at the impact point. |
| [normal](RaycastHit-normal.md) | The normal of the surface the ray hit. |
| [point](RaycastHit-point.md) | The impact point in world space where the ray hit the collider. |
| [rigidbody](RaycastHit-rigidbody.md) | The Rigidbody of the collider that was hit. If the collider is not attached to a rigidbody then it is null. |
| [textureCoord](RaycastHit-textureCoord.md) | The uv texture coordinate at the collision location. |
| [textureCoord2](RaycastHit-textureCoord2.md) | The secondary uv texture coordinate at the impact point. |
| [transform](RaycastHit-transform.md) | The Transform of the rigidbody or collider that was hit. |
| [triangleIndex](RaycastHit-triangleIndex.md) | The index of the triangle that was hit. |
