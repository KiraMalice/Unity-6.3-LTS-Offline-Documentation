---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Pose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Pose.html"
source_sha256: 461a66a58da877d4b371cecccd8d216e5e960f1632d26bde4356c467d8a19687
---

# Pose

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Representation of a Position, and a Rotation in 3D Space

This structure is used primarily in XR applications to describe the current "pose" of a device in 3D space.

### Static Properties

| Property | Description |
| --- | --- |
| [identity](Pose-identity.md) | Shorthand for pose which represents zero position, and an identity rotation. |

### Properties

| Property | Description |
| --- | --- |
| [forward](Pose-forward.md) | Returns the forward vector of the pose. |
| [position](Pose-position.md) | The position component of the pose. |
| [right](Pose-right.md) | Returns the right vector of the pose. |
| [rotation](Pose-rotation.md) | The rotation component of the pose. |
| [up](Pose-up.md) | Returns the up vector of the pose. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Pose](Pose-ctor.md) | Creates a new pose with the given vector, and quaternion values. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetTransformedBy](Pose.GetTransformedBy.md) | Transforms the current pose into the local space of the provided pose. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Pose-operator_ne.md) | Returns true if two poses are not equal. |
| [operator ==](Pose-operator_eq.md) | Returns true if two poses are equal. |
