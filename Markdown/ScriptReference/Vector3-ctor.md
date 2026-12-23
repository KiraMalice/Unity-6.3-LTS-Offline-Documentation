---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-ctor.html"
source_sha256: 260733e04aecb611a526d2c11d94eed320ea5308ffcdb87b1676dece113a2d08
---

# Vector3 Constructor

## Declaration

```csharp
public Vector3(float x,
float y,
float z);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x component of the vector. |
| y | The y component of the vector. |
| z | The z component of the vector. |

### Description

Creates a new three-dimensional vector or point.

The x, y, z parameters are used to initialize the corresponding x,y,z vector components.

```csharp
// Attach this script to a GameObject.
// Attach a Rigidbody component to the GameObject (Click Add Component button in the Inspector window and go to Physics<Rigidbody)
// This script moves a GameObject upwards using a Vector3
using UnityEngine;

public class Vector3CtorExample : MonoBehaviour
{
    Vector3 m_YDirectionVector;
    Rigidbody m_Rigidbody;
    float m_Speed = 2.0f;

    void Start()
    {
        // Initialize the Y direction vector
        m_YDirectionVector = new Vector3(0.0f, 1.0f, 0.0f);
        // Fetch the RigidBody you attach to the GameObject
        m_Rigidbody = GetComponent<Rigidbody>();
    }

    void Update()
    {
        // Move the RigidBody m_Speed units per second  in the Y direction
        m_Rigidbody.linearVelocity = m_YDirectionVector * m_Speed;
    }
}
```

---

## Declaration

```csharp
public Vector3(float x,
float y);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x component of the vector. |
| y | The y component of the vector. |

### Description

Creates a new three dimensional vector or point in the xy-plane.

The x, y parameters are used to set the x,y vector components and the `z` component is set to zero.
