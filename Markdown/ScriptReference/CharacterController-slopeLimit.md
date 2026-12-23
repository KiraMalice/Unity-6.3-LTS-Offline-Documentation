---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-slopeLimit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-slopeLimit.html"
source_sha256: 359eddce2812d092bcbbb3114e217842b9f8a1fdbbd4f1be30ca68c8d88b0678
---

# [CharacterController](CharacterController.md).slopeLimit

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public float slopeLimit;
```

### Description

The character controllers slope limit in degrees.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Set the controller slope limit to 45 degrees
    CharacterController controller;

    void Start()
    {
        controller = GetComponent<CharacterController>();
        controller.slopeLimit = 45.0f;
    }
}
```
