---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OverlapSphereCommand-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OverlapSphereCommand-ctor.html"
source_sha256: 8e47bc242c5986ea6a963be93dc88bff882abc37ed4ec519a161a49acf446567
---

# OverlapSphereCommand Constructor

## Declaration

```csharp
public OverlapSphereCommand(Vector3 point,
float radius,
QueryParameters queryParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The center of the sphere. |
| radius | The radius of the sphere. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask or hit triggers. |

### Description

Create an OverlapSphereCommand.

This query is run in the default physics scene.

---

## Declaration

```csharp
public OverlapSphereCommand(PhysicsScene physicsScene,
Vector3 point,
float radius,
QueryParameters queryParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsScene | The physics scene to run the overlap sphere query in. |
| point | The center of the sphere. |
| radius | The radius of the sphere. |
| queryParameters | Structure for specifying additional parameters for a batch query such as layer mask or hit triggers. |

### Description

Create an OverlapSphereCommand.
