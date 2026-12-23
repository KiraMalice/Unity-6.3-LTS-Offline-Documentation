---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WindZone-mode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WindZone-mode.html"
source_sha256: ea118d75bf32e94d99eb4a6d2b5e0859c3f2ffb98a54aeaac6330985e47f0e49
---

# [WindZone](WindZone.md).mode

[Switch to Manual](../Manual/class-WindZone.md "Go to WindZone Component in the Manual")

## Declaration

```csharp
public WindZoneMode mode;
```

### Description

Defines the type of wind zone to be used (Spherical or Directional).

```csharp
// Creates a Directional Wind Zone.
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var wind = gameObject.AddComponent<WindZone>();
        wind.mode = WindZoneMode.Directional;
    }
}
```
