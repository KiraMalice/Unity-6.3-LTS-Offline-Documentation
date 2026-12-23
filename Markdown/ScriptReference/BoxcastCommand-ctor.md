---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoxcastCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoxcastCommand-ctor.html"
source_sha256: 0d4acacd999d141535779945d5da035f5bc2d5e8b675d9487d579a6c8587abef
---

# BoxcastCommand Constructor

## Declaration

```csharp
public BoxcastCommand(Vector3 center,
Vector3 halfExtents,
Quaternion orientation,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center of the box. |
| halfExtents | The half size of the box in each dimension. |
| orientation | The rotation of the box. |
| direction | The direction in which to sweep the box. |
| distance | The maximum length of the cast. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit triggers and hit backfaces. |

### Description

Creates a BoxcastCommand.

This command is run in the default physics scene.

---

## Declaration

```csharp
public BoxcastCommand(PhysicsScene physicsScene,
Vector3 center,
Vector3 halfExtents,
Quaternion orientation,
Vector3 direction,
QueryParameters queryParameters,
float distance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the command in. |
| center | The center of the box. |
| halfExtents | The half size of the box in each dimension. |
| orientation | The rotation of the box. |
| direction | The direction in which to sweep the box. |
| distance | The maximum length of the cast. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit triggers and hit backfaces. |

### Description

Creates a BoxcastCommand.

---

## Declaration

```csharp
Obsolete 


public BoxcastCommand(Vector3 center,
Vector3 halfExtents,
Quaternion orientation,
Vector3 direction,
float distance,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center of the box. |
| halfExtents | The half size of the box in each dimension. |
| orientation | The rotation of the box. |
| direction | The direction in which to sweep the box. |
| distance | The maximum length of the cast. |
| layerMask | A LayerMask that is used to selectively filter which colliders are considered when casting a box. |

### Description

Creates a BoxcastCommand.

This command is run in the default physics scene.

---

## Declaration

```csharp
Obsolete 


public BoxcastCommand(PhysicsScene physicsScene,
Vector3 center,
Vector3 halfExtents,
Quaternion orientation,
Vector3 direction,
float distance,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the command in. |
| center | The center of the box. |
| halfExtents | The half size of the box in each dimension. |
| orientation | The rotation of the box. |
| direction | The direction in which to sweep the box. |
| distance | The maximum length of the cast. |
| layerMask | A LayerMask that is used to selectively filter which colliders are considered when casting a box. |

### Description

Creates a BoxcastCommand.
