---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gyroscope-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gyroscope-enabled.html"
source_sha256: 31014bc6720e34053f8916f751c4377afd304264890212f4f3c23d97a1ae5bfe
---

# [Gyroscope](Gyroscope.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Sets or retrieves the enabled status of this gyroscope.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    bool enableTilt;

    void OnGUI()
    {
        if (Input.gyro.enabled)
        {
            GUILayout.Toggle(enableTilt, "Enable tilt control");
        }

        // Other GUI elements...
    }
}
```
