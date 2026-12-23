---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastCommand-ctor.html"
source_sha256: a8e527f47c6daae0094a8800a5077390287399ec043fd7e76cdfc5b88be87b08
---

# RaycastCommand Constructor

## Declaration

```csharp
public RaycastCommand(Vector3 from,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The starting point of the ray in world coordinates. |
| direction | The direction of the ray. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit multiple mesh faces, hit triggers and hit backfaces. |
| distance | The maximum distance the ray should check for collisions. |

### Description

Create a RaycastCommand.

The query is run in the default physics scene.

---

## Declaration

```csharp
public RaycastCommand(PhysicsScene physicsScene,
Vector3 from,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the raycast query in. |
| from | The starting point of the ray in world coordinates. |
| direction | The direction of the ray. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit multiple mesh faces, hit triggers and hit backfaces. |
| distance | The maximum distance the ray should check for collisions. |

### Description

Create a RaycastCommand.

---

## Declaration

```csharp
Obsolete 


public RaycastCommand(Vector3 from,
Vector3 direction,
float distance,
int layerMask,
int maxHits);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The starting point of the ray in world coordinates. |
| direction | The direction of the ray. |
| distance | The maximum distance the ray should check for collisions. |
| layerMask | A [LayerMask](LayerMask.md) that is used to selectively filter which colliders are considered when casting a ray. |
| maxHits | The maximum number of Colliders the ray can hit. |

### Description

Create a RaycastCommand.

The query is run in the default physics scene.

---

## Declaration

```csharp
Obsolete 


public RaycastCommand(PhysicsScene physicsScene,
Vector3 from,
Vector3 direction,
float distance,
int layerMask,
int maxHits);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the raycast query in. |
| from | The starting point of the ray in world coordinates. |
| direction | The direction of the ray. |
| distance | The maximum distance the ray should check for collisions. |
| layerMask | A [LayerMask](LayerMask.md) that is used to selectively filter which colliders are considered when casting a ray. |
| maxHits | The maximum number of Colliders the ray can hit. |

### Description

Create a RaycastCommand.
