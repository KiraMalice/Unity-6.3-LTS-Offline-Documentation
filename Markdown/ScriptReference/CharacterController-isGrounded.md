---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-isGrounded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-isGrounded.html"
source_sha256: 57342761c9c694e2a5cb5e8bbd4ad810672afc0b14f9744da7873efdaae31b1f
---

# [CharacterController](CharacterController.md).isGrounded

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public bool isGrounded;
```

### Description

Was the CharacterController touching the ground during the last move?

Indicates whether the CharacterController was touching the ground during the most recent call to CharacterController.Move or CharacterController.SimpleMove.  
  
 This property is updated after each call to Move, based on collision detection with the ground. It returns true if the controller collided with any object below it during the movement — typically used to determine if the character is standing on a surface (e.g., terrain, platform, floor).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    CharacterController characterController;

    void Start()
    {
        characterController = GetComponent<CharacterController>();
    }

    void Update()
    {
        if (characterController.isGrounded)
        {
            print("CharacterController is grounded");
        }
    }
}
```
