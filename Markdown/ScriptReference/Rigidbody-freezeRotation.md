---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-freezeRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-freezeRotation.html"
source_sha256: 25ee6a8f0d263cbd36c6e6cbbb23b5739e1254d147f0a32ed682f4ffdef64dbb
---

# [Rigidbody](Rigidbody.md).freezeRotation

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public bool freezeRotation;
```

### Description

Controls whether physics will change the rotation of the object.

If freezeRotation is enabled, the rotation is not modified by the physics simulation.
This is useful for creating first person shooters,
because the player needs full control of the rotation using the mouse.
Additional resources: [Rigidbody.constraints](Rigidbody-constraints.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Rigidbody m_Rigidbody;

    private void Start()
    {
        //Fetch the Rigidbody from the GameObject with this script attached
        m_Rigidbody = GetComponent<Rigidbody>();
        //Stop the Rigidbody from rotating
        m_Rigidbody.freezeRotation = true;
    }
}
```
