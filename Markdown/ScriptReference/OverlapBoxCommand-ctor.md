---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OverlapBoxCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OverlapBoxCommand-ctor.html"
source_sha256: 89e07a548d4d52466e45b82bf2d768c23e3241b9d970fb7ab145beea56bb0200
---

# OverlapBoxCommand Constructor

## Declaration

```csharp
public OverlapBoxCommand(Vector3 center,
Vector3 halfExtents,
Quaternion orientation,
QueryParameters queryParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center of the box. |
| halfExtents | The half of the size of the box in each dimension. |
| orientation | The orientation of the box. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask, hit triggers. |

### Description

Create an OverlapBoxCommand.

The query is run in the default physics scene.

---

## Declaration

```csharp
public OverlapBoxCommand(PhysicsScene physicsScene,
Vector3 center,
Vector3 halfExtents,
Quaternion orientation,
QueryParameters queryParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the overlap box query in. |
| center | The center of the box. |
| halfExtents | Half of the size of the box in each dimension. |
| orientation | The orientation of the box. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask or hit triggers. |

### Description

Create a OverlapBoxCommand.
