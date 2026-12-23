---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-stepOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-stepOffset.html"
source_sha256: 3602e33b53cc739ba3d04eeb2af01efa01271079b2a1423767840ac24637e6f2
---

# [CharacterController](CharacterController.md).stepOffset

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public float stepOffset;
```

### Description

The character controllers step offset in meters.

The maximum height in meters that the character can climb over automatically when moving. This is used to allow the character to smoothly step over small obstacles like stairs or ledges instead of colliding with them.  
  
Increasing the `stepOffset` allows the character to step over taller obstacles without jumping. Decreasing the value restricts the character to only stepping over smaller objects.

- **Higher values** allow smoother traversal over high steps or uneven terrain, but may cause unrealistic movement if set too high (e.g., stepping over full-height walls).
- **Lower values** make the character collide with even small obstacles, potentially requiring jumping or custom logic to overcome them.

This value works in conjunction with the slope limit—if an obstacle’s slope is too steep, even within the `stepOffset`, it might still block movement.  
  
**Note:** See the Manual page [Character Controller component](../Manual/class-CharacterController.md) which describes `stepOffset` in detail.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public CharacterController controller;

    void Example()
    {
        controller = GetComponent<CharacterController>();
        // Allow the character to step over obstacles up to 0.5 meters high
        controller.stepOffset = 0.5f;
    }
}
```
