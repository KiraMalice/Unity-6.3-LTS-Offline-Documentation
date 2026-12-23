---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-enabled.html"
source_sha256: af146d072e834340d74836e598f2fa597ae88c88d809dbfb1e72e4a73e5fd9dc
---

# [Cloth](Cloth.md).enabled

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public bool enabled;
```

### Description

Is this cloth enabled?

This is the same as the checkbox next to the component label in the inspector.
A disabled cloth component will not update it's physics simulation, so you can use this to suspend the simulation of cloth
objects when they are not needed, as cloth simulation is a very CPU-intensive task.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        GetComponent<Cloth>().enabled = false;
    }
}
```
