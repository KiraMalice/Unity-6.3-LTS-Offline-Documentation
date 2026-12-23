---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WindZoneMode.Directional.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WindZoneMode.Directional.html"
source_sha256: 677b76db04638a42a6198a3b1cac9fe2239c7e6616b938495e020da7fa53cf4d
---

# [WindZoneMode](WindZoneMode.md).Directional

## Declaration

```csharp

```

### Description

Wind zone affects the entire Scene in one direction.

```csharp
// Creates a Directional Wind Zone that blows wind up.
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var wind = gameObject.AddComponent<WindZone>();
        wind.mode = WindZoneMode.Directional;
        transform.rotation = Quaternion.LookRotation(Vector3.up);
    }
}
```
