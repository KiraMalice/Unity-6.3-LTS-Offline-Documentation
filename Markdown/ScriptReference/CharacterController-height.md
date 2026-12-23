---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-height.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-height.html"
source_sha256: b7e4b5c5bf090073df338505715e2b2be71f03707b745fb66feccea0e1dfcfae
---

# [CharacterController](CharacterController.md).height

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public float height;
```

### Description

The height of the character's capsule.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Set the controller height to 2.0
    CharacterController controller;

    void Start()
    {
        controller = GetComponent<CharacterController>();
        controller.height = 2.0f;
    }
}
```
