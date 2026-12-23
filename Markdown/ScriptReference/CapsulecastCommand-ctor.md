---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CapsulecastCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CapsulecastCommand-ctor.html"
source_sha256: 2f915984248e5975ff0c41ea995853758eed9d46e9abab55992e32c1841a769e
---

# CapsulecastCommand Constructor

## Declaration

```csharp
public CapsulecastCommand(Vector3 p1,
Vector3 p2,
float radius,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| p1 | The center of the sphere at the `start` of the capsule. |
| p2 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| direction | The direction of the capsule cast. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit triggers and hit backfaces. |
| distance | The maximum length of the sweep. |

### Description

Creates a CapsulecastCommand.

This command is run in the default physics scene.

---

## Declaration

```csharp
public CapsulecastCommand(PhysicsScene physicsScene,
Vector3 p1,
Vector3 p2,
float radius,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the command in. |
| p1 | The center of the sphere at the `start` of the capsule. |
| p2 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| direction | The direction of the capsule cast. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit triggers and hit backfaces. |
| distance | The maximum length of the sweep. |

### Description

Creates a CapsulecastCommand.

---

## Declaration

```csharp
Obsolete 


public CapsulecastCommand(Vector3 p1,
Vector3 p2,
float radius,
Vector3 direction,
float distance,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| p1 | The center of the sphere at the `start` of the capsule. |
| p2 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| direction | The direction of the capsule cast. |
| distance | The maximum length of the sweep. |
| layerMask | The [LayerMask](LayerMask.md) that selectively ignores Colliders when casting a capsule. |

### Description

Creates a CapsulecastCommand.

This command is run in the default physics scene.

---

## Declaration

```csharp
Obsolete 


public CapsulecastCommand(PhysicsScene physicsScene,
Vector3 p1,
Vector3 p2,
float radius,
Vector3 direction,
float distance,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the command in. |
| p1 | The center of the sphere at the `start` of the capsule. |
| p2 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| direction | The direction of the capsule cast. |
| distance | The maximum length of the sweep. |
| layerMask | The [LayerMask](LayerMask.md) that selectively ignores Colliders when casting a capsule. |

### Description

Creates a CapsulecastCommand.
