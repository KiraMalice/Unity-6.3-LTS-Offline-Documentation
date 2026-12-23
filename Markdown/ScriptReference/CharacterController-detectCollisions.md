---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-detectCollisions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-detectCollisions.html"
source_sha256: df021725696344d20976a11a901d191b499f661dcce247f6e2293c5bc2cff39b
---

# [CharacterController](CharacterController.md).detectCollisions

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public bool detectCollisions;
```

### Description

Determines whether other rigidbodies or character controllers collide with this character controller (by default this is always enabled).

This method does not affect collisions detected during the character controller's movement but rather decides whether an
incoming collider will be blocked by the controller's collider. For example, a box collider in the Scene will block the movement of the controller,
but the box may still fall through the controller if detectCollisions is false.
This property is useful to disable the character controller temporarily. For example, you might want to mount a character into a car and
disable collision detection until it exits the car again.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    CharacterController controller;

    void Start()
    {
        controller = GetComponent<CharacterController>();
        controller.detectCollisions = false;
    }
}
```
