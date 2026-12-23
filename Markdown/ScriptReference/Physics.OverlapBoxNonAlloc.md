---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.OverlapBoxNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.OverlapBoxNonAlloc.html"
source_sha256: 406b691db36636be2c8c37c4a0e0bbc9e1d20c024b2abece095281451700e60c
---

# [Physics](Physics.md).OverlapBoxNonAlloc

## Declaration

```csharp
public static int OverlapBoxNonAlloc(Vector3 center,
Vector3 halfExtents,
Collider[] results,
Quaternion orientation = Quaternion.identity,
int mask = AllLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | Center of the box. |
| halfExtents | Half of the size of the box in each dimension. |
| results | The buffer to store the results in. |
| orientation | Rotation of the box. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of colliders stored in `results`.

### Description

Find all colliders touching or inside of the given box, and store them into the buffer.
