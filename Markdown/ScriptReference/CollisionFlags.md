---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CollisionFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CollisionFlags.html"
source_sha256: aabd45a11caebe0304c70548e40200454381a0d4e0dfa5d522c7dda81c2cffcd
---

# CollisionFlags

enumeration

## Declaration

```csharp

```

### Description

CollisionFlags is a bitmask returned by CharacterController.Move.

It gives you a broad overview of where your character collided with any other objects.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        CharacterController controller = GetComponent<CharacterController>();

        if (controller.collisionFlags == CollisionFlags.None)
        {
            print("Free floating!");
        }

        if ((controller.collisionFlags & CollisionFlags.Sides) != 0)
        {
            print("Touching sides!");
        }

        if (controller.collisionFlags == CollisionFlags.Sides)
        {
            print("Only touching sides, nothing else!");
        }

        if ((controller.collisionFlags & CollisionFlags.Above) != 0)
        {
            print("Touching Ceiling!");
        }

        if (controller.collisionFlags == CollisionFlags.Above)
        {
            print("Only touching Ceiling, nothing else!");
        }

        if ((controller.collisionFlags & CollisionFlags.Below) != 0)
        {
            print("Touching ground!");
        }

        if (controller.collisionFlags == CollisionFlags.Below)
        {
            print("Only touching ground, nothing else!");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](CollisionFlags.None.md) | CollisionFlags is a bitmask returned by CharacterController.Move. |
| [Sides](CollisionFlags.Sides.md) | CollisionFlags is a bitmask returned by CharacterController.Move. |
| [Above](CollisionFlags.Above.md) | CollisionFlags is a bitmask returned by CharacterController.Move. |
| [Below](CollisionFlags.Below.md) | CollisionFlags is a bitmask returned by CharacterController.Move. |
