---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-enabled.html"
source_sha256: 2fb462272b883e26b367da21c0205763003ede1b01d1dc568c6b856605cd20c8
---

# [Renderer](Renderer.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Makes the rendered 3D object visible if enabled.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer>();
        rend.enabled = true;
    }

    // Toggle the Object's visibility each second.
    void Update()
    {
        // Find out whether current second is odd or even
        bool oddeven = Mathf.FloorToInt(Time.time) % 2 == 0;

        // Enable renderer accordingly
        rend.enabled = oddeven;
    }
}
```
