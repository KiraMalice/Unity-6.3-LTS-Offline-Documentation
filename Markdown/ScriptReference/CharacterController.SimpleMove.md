---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController.SimpleMove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController.SimpleMove.html"
source_sha256: c77842166c71cd84a0129c986f8a32559cac6030c712d07d47cfa005ec354a00
---

# [CharacterController](CharacterController.md).SimpleMove

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public bool SimpleMove(Vector3 speed);
```

### Description

Moves the character with `speed`.

Velocity along the y-axis is ignored.
Speed is in units/s. Gravity is automatically applied.
Returns true if the character is grounded.
It is recommended that you make only one call to [Move](CharacterController.Move.md) or [SimpleMove](CharacterController.SimpleMove.md) per frame.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

[RequireComponent(typeof(CharacterController))]
public class CharacterMover : MonoBehaviour
{
    private float moveSpeed = 3.0f;
    private float rotationSpeed = 90.0f; // degrees per second

    public CharacterController characterController;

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

    void Update()
    {
        // Rotate character
        transform.Rotate(Vector3.up, moveAction.action.ReadValue<Vector2>().x * rotationSpeed * Time.deltaTime);

        // Move character
        Vector3 moveDirection = transform.forward * moveAction.action.ReadValue<Vector2>().y * moveSpeed;
        
        characterController.SimpleMove(moveDirection);
    }
}
```
