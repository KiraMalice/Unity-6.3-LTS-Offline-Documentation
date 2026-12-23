---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OverlapCapsuleCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OverlapCapsuleCommand-ctor.html"
source_sha256: 4790ab2e1223d7e792c40ea1fb6e8cede0ac748814cf885e894bad9cb28e6d1d
---

# OverlapCapsuleCommand Constructor

## Declaration

```csharp
public OverlapCapsuleCommand(Vector3 point0,
Vector3 point1,
float radius,
QueryParameters queryParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point0 | The center of the sphere at the `start` of the capsule. |
| point1 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask or hit triggers. |

### Description

Create an OverlapCapsuleCommand.

The query is run in the default physics scene.

---

## Declaration

```csharp
public OverlapCapsuleCommand(PhysicsScene physicsScene,
Vector3 point0,
Vector3 point1,
float radius,
QueryParameters queryParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene this command is run in. |
| point0 | The center of the sphere at the `start` of the capsule. |
| point1 | The center of the sphere at the `end` of the capsule. |
| radius | The radius of the capsule. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask or hit triggers. |

### Description

Create an OverlapCapsuleCommand.
