---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpherecastCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpherecastCommand-ctor.html"
source_sha256: 589b559e0a069cf76f1db223157e992e95c07510b292eb2b6d4fcc31c390c74a
---

# SpherecastCommand Constructor

## Declaration

```csharp
public SpherecastCommand(Vector3 origin,
float radius,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The starting point of the sphere cast. |
| radius | The radius of the casting sphere. |
| direction | The direction of the sphere cast. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit triggers and hit backfaces. |
| distance | The maximum distance the cast should check for collisions. |

### Description

Creates a SpherecastCommand.

The command is run in the default physics scene.

---

## Declaration

```csharp
public SpherecastCommand(PhysicsScene physicsScene,
Vector3 origin,
float radius,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the command in. |
| origin | The starting point of the sphere cast. |
| radius | The radius of the casting sphere. |
| direction | The direction of the sphere cast. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit triggers and hit backfaces. |
| distance | The maximum distance the cast should check for collisions. |

### Description

Creates a SpherecastCommand.

---

## Declaration

```csharp
Obsolete 


public SpherecastCommand(Vector3 origin,
float radius,
Vector3 direction,
float distance,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The starting point of the sphere cast. |
| radius | The radius of the casting sphere. |
| direction | The direction of the sphere cast. |
| distance | The maximum distance the cast should check for collisions. |
| layerMask | The [LayerMask](LayerMask.md) that selectively ignores Colliders when casting a sphere. |

### Description

Creates a SpherecastCommand.

The command is run in the default physics scene.

---

## Declaration

```csharp
Obsolete 


public SpherecastCommand(PhysicsScene physicsScene,
Vector3 origin,
float radius,
Vector3 direction,
float distance,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the command in. |
| origin | The starting point of the sphere cast. |
| radius | The radius of the casting sphere. |
| direction | The direction of the sphere cast. |
| distance | The maximum distance the cast should check for collisions. |
| layerMask | The [LayerMask](LayerMask.md) that selectively ignores Colliders when casting a sphere. |

### Description

Creates a SpherecastCommand.
