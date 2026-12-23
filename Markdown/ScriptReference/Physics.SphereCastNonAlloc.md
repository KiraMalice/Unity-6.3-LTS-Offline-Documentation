---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.SphereCastNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.SphereCastNonAlloc.html"
source_sha256: 9eb9fc793458b6bc646a6af15b72fbcf796d8fb12020c69b75ef549674c0a411
---

# [Physics](Physics.md).SphereCastNonAlloc

## Declaration

```csharp
public static int SphereCastNonAlloc(Vector3 origin,
float radius,
Vector3 direction,
RaycastHit[] results,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The center of the sphere at the start of the sweep. |
| radius | The radius of the sphere. |
| direction | The direction in which to sweep the sphere. |
| results | The buffer to save the hits into. |
| maxDistance | The max length of the sweep. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a sphere. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of hits stored into the `results` buffer.

### Description

Cast sphere along the direction and store the results into buffer.

This is variant of [Physics.SphereCastAll](Physics.SphereCastAll.md), but instead of allocating the array with the results of the query, it stores the results into the user-provided array. It will only compute as many hits as fit into the buffer, and store them in no particular order. It's not guaranteed that it will store only the closest hits. Generates no garbage.

---

## Declaration

```csharp
public static int SphereCastNonAlloc(Ray ray,
float radius,
RaycastHit[] results,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The starting point and direction of the ray into which the sphere sweep is cast. |
| radius | The radius of the sphere. |
| results | The buffer to save the results to. |
| maxDistance | The max length of the sweep. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a sphere. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**int**
The amount of hits stored into the `results` buffer.

### Description

Cast sphere along the direction and store the results into buffer.
