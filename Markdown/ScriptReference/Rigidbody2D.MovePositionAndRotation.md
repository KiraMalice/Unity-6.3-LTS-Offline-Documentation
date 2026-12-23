---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.MovePositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.MovePositionAndRotation.html"
source_sha256: 8dcb08b2d94f67b840ad7d8bcfeef48da66f7d3bab80858753e3ccf9f64fcfd3
---

# [Rigidbody2D](Rigidbody2D.md).MovePositionAndRotation

## Declaration

```csharp
public void MovePositionAndRotation(Vector2 position,
float angle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to move the rigidbody to. |
| angle | The angle to move the rigidbody to. |

### Description

Moves the rigidbody position to `position` and the rigidbody angle to `angle`.

This is a combination of calling both [MovePosition](Rigidbody2D.MovePosition.md) and [MoveRotation](Rigidbody2D.MoveRotation.md). This can be used to increase performance by not having to perform two separate calls to queue movements.  
  
For more details on the operation of movement using these methods, refer to [Rigidbody2D.MovePosition](Rigidbody2D.MovePosition.md) and [Rigidbody2D.MoveRotation](Rigidbody2D.MoveRotation.md).

---

## Declaration

```csharp
public void MovePositionAndRotation(Vector2 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to move the rigidbody to. |
| rotation | The rotation to move the rigidbody to. Only the Z-Axis rotation is used from the full 3D Quaternion rotation. |

### Description

Moves the rigidbody position to `position` and the rigidbody angle to `rotation`.

This is a combination of calling both [MovePosition](Rigidbody2D.MovePosition.md) and [MoveRotation](Rigidbody2D.MoveRotation.md). This can be used to increase performance by not having to perform two separate calls to queue movements.  
  
For more details on the operation of movement using these methods, refer to [Rigidbody2D.MovePosition](Rigidbody2D.MovePosition.md) and [Rigidbody2D.MoveRotation](Rigidbody2D.MoveRotation.md).
