---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.CheckBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.CheckBox.html"
source_sha256: b3fc6677da518ae1ca309c5460b65a1c9b63f3bb629b1f5b9df19b6e2d183c32
---

# [Physics](Physics.md).CheckBox

## Declaration

```csharp
public static bool CheckBox(Vector3 center,
Vector3 halfExtents,
Quaternion orientation = Quaternion.identity,
int layermask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | Center of the box. |
| halfExtents | Half the size of the box in each dimension. |
| orientation | Rotation of the box. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**bool**
True, if the box overlaps with any colliders.

### Description

Check whether the given box overlaps with other colliders or not.
