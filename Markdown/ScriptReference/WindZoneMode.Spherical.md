---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WindZoneMode.Spherical.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WindZoneMode.Spherical.html"
source_sha256: 1e935ca9894ff70ee02e32e245a775af5aac2e2bb716219de7d10295fec22efb
---

# [WindZoneMode](WindZoneMode.md).Spherical

## Declaration

```csharp

```

### Description

Wind zone only has an effect inside the radius, and has a falloff from the center towards the edge.

```csharp
// Creates a Spherical Wind Zone.
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var wind = gameObject.AddComponent<WindZone>();
        wind.mode = WindZoneMode.Spherical;
    }
}
```
