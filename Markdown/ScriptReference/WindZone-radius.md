---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WindZone-radius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WindZone-radius.html"
source_sha256: e56840aaa0e7f3fce2d08f5539de6a078e54d13906520a44767e20204a1349bc
---

# [WindZone](WindZone.md).radius

[Switch to Manual](../Manual/class-WindZone.md "Go to WindZone Component in the Manual")

## Declaration

```csharp
public float radius;
```

### Description

Radius of the Spherical Wind Zone (only active if the WindZoneMode is set to Spherical).

```csharp
// Creates a Spherical Wind Zone and sets its radius to 10.
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var wind = gameObject.AddComponent<WindZone>();
        wind.mode = WindZoneMode.Spherical;
        wind.radius = 10f;
    }
}
```
