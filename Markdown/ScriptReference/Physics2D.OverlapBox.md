---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.OverlapBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.OverlapBox.html"
source_sha256: b46c28cd3e1fbf1e7e138c75853aa2fe046b277ef8faf41bf487c7bff1d07549
---

# [Physics2D](Physics2D.md).OverlapBox

## Declaration

```csharp
public static Collider2D OverlapBox(Vector2 point,
Vector2 size,
float angle,
int layerMask = DefaultRaycastLayers,
float minDepth = -Mathf.Infinity,
float maxDepth = Mathf.Infinity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the box. |
| size | The size of the box. |
| angle | The angle of the box. |
| layerMask | Filter to check objects only on specific layers. |
| minDepth | Only include objects with a Z coordinate (depth) greater than this value. |
| maxDepth | Only include objects with a Z coordinate (depth) less than this value. |

### Returns

**Collider2D**
The Collider overlapping the box.

### Description

Checks if a Collider falls within a box area.

The box is defined by its center coordinate in world space and by its size. The optional *layerMask* allows the test to check only for objects on specific layers.  
  
Although the Z axis is not relevant for rendering or collisions in 2D, you can use the *minDepth* and *maxDepth* parameters to filter objects based on their Z coordinate. If more than one Collider falls within the box then the one returned will be the one with the lowest Z coordinate value. Null is returned if there are no Colliders in the box.  
  
Additional resources: [OverlapBoxAll](Physics2D.OverlapBoxAll.md).

---

## Declaration

```csharp
public static int OverlapBox(Vector2 point,
Vector2 size,
float angle,
ContactFilter2D contactFilter,
Collider2D[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the box. |
| size | The size of the box. |
| angle | The angle of the box. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The array to receive results. The size of the array determines the maximum number of results that can be returned. |

### Returns

**int**
Returns the number of results placed in the `results` array.

### Description

Checks if a Collider falls within a box area.

This function returns the number of Colliders found and places those Colliders in the `results` array.

---

## Declaration

```csharp
public static int OverlapBox(Vector2 point,
Vector2 size,
float angle,
ContactFilter2D contactFilter,
List<Collider2D> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the box. |
| size | The size of the box. |
| angle | The angle of the box. |
| contactFilter | The contact filter used to filter the results differently, such as by layer mask, Z depth. Note that normal angle is not used for overlap testing. |
| results | The list to receive results. |

### Returns

**int**
Returns the number of results placed in the `results` list.

### Description

Checks if a Collider falls within a box area.

The integer return value is the number of results written into the `results` list. The results list will be resized if it doesn't contain enough elements to report all the results. This prevents memory from being allocated for results when the `results` list does not need to be resized, and improves garbage collection performance when the query is performed frequently.
