---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-center.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-center.html"
source_sha256: ea2b67270066ef3a707004a4880bc7e6a804ff091b57b698fdce783436ebfccd
---

# [CharacterController](CharacterController.md).center

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public Vector3 center;
```

### Description

The center of the character's capsule relative to the transform's position.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    CharacterController controller;
    private void Start()
    {
        controller = GetComponent<CharacterController>();
        controller.center = new Vector3(0, 1, 0);
    }
}
```
