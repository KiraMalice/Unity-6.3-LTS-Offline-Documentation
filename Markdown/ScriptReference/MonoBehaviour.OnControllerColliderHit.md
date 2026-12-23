---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnControllerColliderHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnControllerColliderHit.html"
source_sha256: c8a9fc6bab625074070349b5b77491cfd1748784d800be7277256f5db3c7ba48
---

# [MonoBehaviour](MonoBehaviour.md).OnControllerColliderHit(ControllerColliderHit)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| hit | The [ControllerColliderHit](ControllerColliderHit.md) data associated with this collision. |

### Description

OnControllerColliderHit is called when the [CharacterController](CharacterController.md) component hits a collider while performing a Move.

Use this to implement behaviour like pushing rigidbodies, playing sounds, or triggering events in response to objects colliding with the character.  
  
 Additional resources: [CharacterController](CharacterController.md), [Collider](Collider.md)

```csharp
// This script pushes all rigidbodies that the character touches

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float pushPower = 2.0F;

    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        Rigidbody body = hit.collider.attachedRigidbody;

        // no rigidbody
        if (body == null || body.isKinematic)
            return;

        // We dont want to push objects below us
        if (hit.moveDirection.y < -0.3f)
            return;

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
