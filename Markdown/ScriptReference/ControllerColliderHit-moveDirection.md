---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ControllerColliderHit-moveDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ControllerColliderHit-moveDirection.html"
source_sha256: b08b7a1cf0c72c1ea542408ae55d00b839399e7aacd102fdc7a5a6f025f990fb
---

# [ControllerColliderHit](ControllerColliderHit.md).moveDirection

## Declaration

```csharp
public Vector3 moveDirection;
```

### Description

The direction the CharacterController was moving in when the collision occured.

This is the direction that the CharacterController was moving in when the collision occured. It can be used to find a reasonable direction to apply forces to touched rigidbodies.  
  
Note that this is not necessarily the same as the movement vector passed to [CharacterController.Move](CharacterController.Move.md) or [CharacterController.SimpleMove](CharacterController.SimpleMove.md). The CharacterController uses a sequence of motions to perform a move in accordance with the move direction and the step Offset, in order to step over obstacles. moveDirection will be the direction of the motion during which the collision was detected.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnControllerColliderHit(ControllerColliderHit hit)
    {
        Debug.Log(hit.moveDirection);
    }
}
```
