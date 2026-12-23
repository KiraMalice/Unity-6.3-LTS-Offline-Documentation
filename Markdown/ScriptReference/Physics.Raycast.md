---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.Raycast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.Raycast.html"
source_sha256: 1e4fdf14d792cef1494281e3b34cd1005a6227496275ae6fa14b0e746bc1b3b0
---

# [Physics](Physics.md).Raycast

## Declaration

```csharp
public static bool Raycast(Vector3 origin,
Vector3 direction,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The starting point of the ray in world coordinates. |
| direction | The direction of the ray. |
| maxDistance | The max distance the ray should check for collisions. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**bool**
Returns true if the ray intersects with a Collider, otherwise false.

### Description

Casts a ray, from point `origin`, in direction `direction`, of length `maxDistance`, against all colliders in the Scene.

To select which layers a ray should collide with, use a [LayerMask](LayerMask.md).  
  
Specifying `queryTriggerInteraction` allows you to control whether or not Trigger colliders generate a hit, or whether to use the global [Physics.queriesHitTriggers](Physics-queriesHitTriggers.md) setting.  
  
**Notes:** Raycasts will not detect Colliders for which the Raycast origin is inside the Collider. In all these examples [FixedUpdate](PlayerLoop.FixedUpdate.md) is used rather than [Update](PlayerLoop.Update.md). Refer to [Order of execution for event functions](../Manual/execution-order.md) to understand the difference between [Update](PlayerLoop.Update.md) and [FixedUpdate](PlayerLoop.FixedUpdate.md), and to see how they relate to physics queries.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    LayerMask layerMask;

    void Awake()
    {
        layerMask = LayerMask.GetMask("Wall", "Character");
    }

    // See Order of Execution for Event Functions for information on FixedUpdate() and Update() related to physics queries
    void FixedUpdate()
    {

        RaycastHit hit;
        // Does the ray intersect any objects excluding the player layer
        if (Physics.Raycast(transform.position, transform.TransformDirection(Vector3.forward), out hit, Mathf.Infinity, layerMask))

        {
            Debug.DrawRay(transform.position, transform.TransformDirection(Vector3.forward) * hit.distance, Color.yellow);
            Debug.Log("Did Hit");
        }
        else
        {
            Debug.DrawRay(transform.position, transform.TransformDirection(Vector3.forward) * 1000, Color.white);
            Debug.Log("Did not Hit");
        }

    }
}
```

This example creates a simple Raycast, projecting forwards from the position of the object's current position, extending for 10 units.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    // See Order of Execution for Event Functions for information on FixedUpdate() and Update() related to physics queries
    void FixedUpdate()
    {
        Vector3 fwd = transform.TransformDirection(Vector3.forward);

        if (Physics.Raycast(transform.position, fwd, 10))
            print("There is something in front of the object!");
    }
}
```

---

## Declaration

```csharp
public static bool Raycast(Vector3 origin,
Vector3 direction,
out RaycastHit hitInfo,
float maxDistance,
int layerMask,
QueryTriggerInteraction queryTriggerInteraction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The starting point of the ray in world coordinates. |
| direction | The direction of the ray. |
| hitInfo | If true is returned, `hitInfo` will contain more information about where the closest collider was hit. (Additional resources: [RaycastHit](RaycastHit.md)). |
| maxDistance | The max distance the ray should check for collisions. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**bool**
Returns true when the ray intersects any collider, otherwise false.

### Description

Casts a ray against all colliders in the Scene and returns detailed information on what was hit.

This example reports the distance between the current object and the reported Collider:

```csharp
using UnityEngine;

public class RaycastExample : MonoBehaviour
{
    // See Order of Execution for Event Functions for information on FixedUpdate() and Update() related to physics queries
    void FixedUpdate()
    {
        RaycastHit hit;

        if (Physics.Raycast(transform.position, -Vector3.up, out hit))
            print("Found an object - distance: " + hit.distance);
    }
}
```

This example re-introduces the `maxDistance` parameter to limit how far ahead to cast the Ray:

```csharp
using UnityEngine;

public class RaycastExample : MonoBehaviour
{
    // See Order of Execution for Event Functions for information on FixedUpdate() and Update() related to physics queries
    void FixedUpdate()
    {
        RaycastHit hit;

        if (Physics.Raycast(transform.position, -Vector3.up, out hit, 100.0f))
            print("Found an object - distance: " + hit.distance);
    }
}
```

---

## Declaration

```csharp
public static bool Raycast(Ray ray,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The starting point and direction of the ray. |
| maxDistance | The max distance the ray should check for collisions. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**bool**
Returns true when the ray intersects any collider, otherwise false.

### Description

Same as above using `ray.origin` and `ray.direction` instead of `origin` and `direction`.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;
                        
public class ExampleClass : MonoBehaviour
{
    // See Order of Execution for Event Functions for information on FixedUpdate() and Update() related to physics queries
    void FixedUpdate()
    {
        Ray ray = Camera.main.ScreenPointToRay(Mouse.current.position.ReadValue());
        if (Physics.Raycast(ray, 100))
            print("Hit something!");
    }
}
```

---

## Declaration

```csharp
public static bool Raycast(Ray ray,
out RaycastHit hitInfo,
float maxDistance = Mathf.Infinity,
int layerMask = DefaultRaycastLayers,
QueryTriggerInteraction queryTriggerInteraction = QueryTriggerInteraction.UseGlobal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ray | The starting point and direction of the ray. |
| hitInfo | If true is returned, `hitInfo` will contain more information about where the closest collider was hit. (Additional resources: [RaycastHit](RaycastHit.md)). |
| maxDistance | The max distance the ray should check for collisions. |
| layerMask | A [Layer mask](../Manual/Layers.md) that is used to selectively filter which colliders are considered when casting a ray. |
| queryTriggerInteraction | Specifies whether this query should hit Triggers. |

### Returns

**bool**
Returns true when the ray intersects any collider, otherwise false.

### Description

Same as above using `ray.origin` and `ray.direction` instead of `origin` and `direction`.

This example draws a line along the length of the Ray whenever a collision is detected:

```csharp
using UnityEngine;
using UnityEngine.InputSystem;
                        
public class ExampleClass : MonoBehaviour
{
    // See Order of Execution for Event Functions for information on FixedUpdate() and Update() related to physics queries
    void FixedUpdate()
    {
        Ray ray = Camera.main.ScreenPointToRay(Mouse.current.position.ReadValue());
        RaycastHit hit;

        if (Physics.Raycast(ray, out hit, 100))
            Debug.DrawLine(ray.origin, hit.point);
    }
}
```
