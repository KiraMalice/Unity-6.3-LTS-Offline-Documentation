---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.LookAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.LookAt.html"
source_sha256: 4ff837004c43336e83f401331c041ef1e2106bc42644099ae4d2d35977d10e57
---

# [Transform](Transform.md).LookAt

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public void LookAt(Transform target);
```

## Declaration

```csharp
public void LookAt(Transform target,
Vector3 worldUp = Vector3.up);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | Object to point towards. |
| worldUp | Vector specifying the upward direction. |

### Description

Rotates the transform so the forward vector points at /target/'s current position.

Then it rotates the transform to point its up direction vector in the direction determined by the `worldUp` parameter.
If you leave out the `worldUp` parameter, the function will use the world y axis. The up vector of the rotation will only match the `worldUp` vector if the forward direction is perpendicular to `worldUp`.

```csharp
using UnityEngine;
// This complete script can be attached to a camera to make it
// continuously point at another object.

public class ExampleClass : MonoBehaviour
{
    public Transform target;

    void Update()
    {
        // Rotate the camera every frame so it keeps looking at the target
        transform.LookAt(target);

        // Same as above, but setting the worldUp parameter to Vector3.left in this example turns the camera on its side
        transform.LookAt(target, Vector3.left);
    }
}
```

---

## Declaration

```csharp
public void LookAt(Vector3 worldPosition);
```

## Declaration

```csharp
public void LookAt(Vector3 worldPosition,
Vector3 worldUp = Vector3.up);
```

### Parameters

| Parameter | Description |
| --- | --- |
| worldPosition | Point to look at. |
| worldUp | Vector specifying the upward direction. |

### Description

Rotates the transform so the forward vector points at `worldPosition`.

Then it rotates the transform to point its up direction vector in the direction hinted at by the `worldUp` vector.
If you leave out the `worldUp` parameter, the function will use the world y axis. The up vector of the rotation will only match the `worldUp` vector if the forward direction is perpendicular to `worldUp`.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        // Point the object at the world origin (0,0,0)
        transform.LookAt(Vector3.zero);
    }
}
```
