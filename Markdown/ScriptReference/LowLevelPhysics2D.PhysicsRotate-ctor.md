---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRotate-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRotate-ctor.html"
source_sha256: fd7ee101f490035e595b1327c8b1086342daadec1d456b4b7748c93041b71a92
---

# [PhysicsRotate](LowLevelPhysics2D.PhysicsRotate.md).PhysicsRotate Constructor

## Declaration

```csharp
public PhysicsRotate();
```

### Description

Create an identity rotation.

---

## Declaration

```csharp
public PhysicsRotate(Vector2 direction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | The direction to use. This cannot be zero length. |

### Description

Create a rotation with the specified direction.

---

## Declaration

```csharp
public PhysicsRotate(float angle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The rotation angle specified, in radians. |

### Returns

**void**
The rotation represented by the specified angle.

### Description

Create a rotation with the specified angle.
NOTE: This cannot be used by Burst as the constructor makes an engine call to ensure the resultant direction is deterministic.

---

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | The Quaternion rotation to use. |
| transformPlane | The transform plane to use. |

### Returns

**void**
The 2D rotation extracted from the specified Quaternion.

### Description

Create a rotation with the specified UnityEngine.Quaternion.
