---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SetRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SetRotation.html"
source_sha256: 25c9641fe25eb3f0c9c32e7212c0710d417ee68a89990d834d20a93bb97280b5
---

# [Rigidbody2D](Rigidbody2D.md).SetRotation

## Declaration

```csharp
public void SetRotation(float angle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The rotation of the Rigidbody (in degrees). |

### Description

Sets the rotation of the [Rigidbody2D](Rigidbody2D.md) to `angle` (given in degrees).

Additional resources: [Rigidbody2D.rotation](Rigidbody2D-rotation.md) and [Rigidbody2D.MoveRotation](Rigidbody2D.MoveRotation.md).

```csharp
using UnityEngine;

// Rotate rigidBody2D every frame.
public class ExampleScript : MonoBehaviour
{
    public Rigidbody2D rigidBody2D;
    public float rotation = 0.0f;

    void Start()
    {
        rigidBody2D = GetComponent<Rigidbody2D>();
    }

    void Update()
    {
        rigidBody2D.SetRotation(rotation);

        rotation += 1.0f;
    }
}
```

---

## Declaration

```csharp
public void SetRotation(Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | Full 3D rotation used to extract only the z-axis rotation. |

### Description

Sets the rotation of the [Rigidbody2D](Rigidbody2D.md) to the z-axis rotation extracted from the full 3D `rotation`.

The z-axis rotation is extracted from the given [Quaternion](Quaternion.md) `rotation` and used as the rotation for [Rigidbody2D](Rigidbody2D.md). It is important to understand that the full 3D rotation isn't used because the [Rigidbody2D](Rigidbody2D.md) only has a single degree of rotational freedom around the z-axis.

```csharp
using UnityEngine;

// Rotate rigidBody2D every frame.
public class ExampleScript : MonoBehaviour
{
    public Rigidbody2D rigidBody2D;
    public float rotation = 0.0f;

    void Start()
    {
        rigidBody2D = GetComponent<Rigidbody2D>();
    }

    void Update()
    {
        var quaternionRotation = Quaternion.Euler(0f, 0f, rotation);
        rigidBody2D.SetRotation(rotation);

        rotation += 1.0f;
    }
}
```
