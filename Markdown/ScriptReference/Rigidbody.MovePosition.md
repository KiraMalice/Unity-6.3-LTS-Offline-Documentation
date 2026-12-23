---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.MovePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.MovePosition.html"
source_sha256: d4c672ac3aff8f4bc8f02634a518eb5003da932b72fe503f6071999865705344
---

# [Rigidbody](Rigidbody.md).MovePosition

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void MovePosition(Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Provides the new position for the [Rigidbody](Rigidbody.md) object. |

### Description

Moves the kinematic [Rigidbody](Rigidbody.md) towards `position`.

[Rigidbody.MovePosition](Rigidbody.MovePosition.md) moves a Rigidbody and complies with the interpolation settings. When Rigidbody interpolation is enabled, [Rigidbody.MovePosition](Rigidbody.MovePosition.md) creates a smooth transition between frames. Unity moves a [Rigidbody](Rigidbody.md) in each `FixedUpdate` call. The `position` occurs in world space. To teleport a [Rigidbody](Rigidbody.md) from one position to another, use [Rigidbody.position](Rigidbody-position.md) instead of [MovePosition](Rigidbody.MovePosition.md).

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class Example : MonoBehaviour
{
    private Rigidbody rb;
    private float moveSpeed = 5f;

    [Header("Input Actions")]
    public InputActionReference moveAction;

    private void OnEnable()
    {
        moveAction.action.Enable();
    }

    private void OnDisable()
    {
        moveAction.action.Disable();
    }
    
    void Awake()
    {
        //Fetch the Rigidbody from the GameObject with this script attached
        rb = GetComponent<Rigidbody>();
    }

    void FixedUpdate()
    {
        //Store user input as a movement vector
        Vector3 m_Input = new Vector3(moveAction.action.ReadValue<Vector2>().x, 0, moveAction.action.ReadValue<Vector2>().y);

        //Apply the movement vector to the current position, which is
        //multiplied by deltaTime and speed for a smooth MovePosition
        rb.MovePosition(transform.position + m_Input * Time.fixedDeltaTime * moveSpeed);
    }
}
```
