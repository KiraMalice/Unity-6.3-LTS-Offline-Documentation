---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.OverlapBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.OverlapBox.html"
source_sha256: 0ccd5154391e36b39fbe6086f4609cbfea76353ca341b1343dbbcda52e9186a3
---

# [PhysicsScene](PhysicsScene.md).OverlapBox

## Declaration

```csharp
public int OverlapBox(Vector3 center,
Vector3 halfExtents,
Collider[] results,
Quaternion orientation = Quaternion.identity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | Center of the box. |
| halfExtents | Half of the size of the box in each dimension. |
| results | The buffer to store the results in. |
| orientation | Rotation of the box. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a box. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of colliders stored in `results`.

### Description

Find all colliders touching or inside of the given box, and store them into the buffer.

Additional resources: [Physics.OverlapBoxNonAlloc](Physics.OverlapBoxNonAlloc.md).
