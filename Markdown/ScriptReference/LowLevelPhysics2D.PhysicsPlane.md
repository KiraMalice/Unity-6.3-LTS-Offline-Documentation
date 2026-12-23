---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsPlane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsPlane.html"
source_sha256: 49a25ead692420781725d8dbd759cb1633eccfa5d40ce20723533bfb5cde543e
---

# PhysicsPlane

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Represents a 2D plane.

### Properties

| Property | Description |
| --- | --- |
| [isValid](LowLevelPhysics2D.PhysicsPlane-isValid.md) | Check if the plane is valid. To be valid, the PhysicsPlane.normal must be normalized. |
| [normal](LowLevelPhysics2D.PhysicsPlane-normal.md) | The plane normal. This must be normalized for the plane to be valid. |
| [offset](LowLevelPhysics2D.PhysicsPlane-offset.md) | The signed distance from the world origin to the plane, measured along PhysicsPlane.normal. A point lies on the plane when its dot product with the normal equals this offset. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetSeparation](LowLevelPhysics2D.PhysicsPlane.GetSeparation.md) | Get the signed separation of a point from a plane. |
