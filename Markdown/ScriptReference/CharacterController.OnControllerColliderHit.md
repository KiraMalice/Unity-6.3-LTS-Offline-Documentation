---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController.OnControllerColliderHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController.OnControllerColliderHit.html"
source_sha256: 915eb24048f9198f0bf45afa8b458a63ca2c2028a5b1d7f0b7fc07a5a98ef487
---

# [CharacterController](CharacterController.md).OnControllerColliderHit(ControllerColliderHit)

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp

```

### Description

OnControllerColliderHit is called when the controller hits a collider while performing a Move.

This can be used to push objects when they collide with the character.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // this script pushes all rigidbodies that the character touches
    float pushPower = 2.0f;
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        Rigidbody body = hit.collider.attachedRigidbody;

        // no rigidbody
        if (body == null || body.isKinematic)
        {
            return;
        }

        // We dont want to push objects below us
        if (hit.moveDirection.y < -0.3)
        {
            return;
        }

        // Calculate push direction from move direction,
        // we only push objects to the sides never up and down
        Vector3 pushDir = new Vector3(hit.moveDirection.x, 0, hit.moveDirection.z);

        // If you know how fast your character is trying to move,
        // then you can also multiply the push velocity by that.

        // Apply the push
        body.velocity = pushDir * pushPower;
    }
}
```
