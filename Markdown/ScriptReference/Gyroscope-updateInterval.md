---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gyroscope-updateInterval.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gyroscope-updateInterval.html"
source_sha256: d1466aa30f2ace855905bae842013f967240c989ab2abc7f884a60a4f53f489d
---

# [Gyroscope](Gyroscope.md).updateInterval

## Declaration

```csharp
public float updateInterval;
```

### Description

Sets or retrieves gyroscope interval in seconds.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Input.gyro.updateInterval = 0.01f;
    }
}
```
