---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compass-rawVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compass-rawVector.html"
source_sha256: 46469c4edddd908b9302c2a58f8f0a600cbda30f824d3df313f2e31c259a1214
---

# [Compass](Compass.md).rawVector

## Declaration

```csharp
public Vector3 rawVector;
```

### Description

The raw geomagnetic data measured in microteslas. (Read Only)

The compass is actually a magnetometer that measures the magnetic
field in the device's XYZ coordinates - in the absence of a stronger
magnet, it will measure the Earth's field from which the compass heading
can be found. This property can be used if you want to make non-standard
use of the compass (eg, find the heading from the X or Z axis of the device).  
  
**Note:** This property is currently not supported on the web platform.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.Label("Magnetometer reading: " + Input.compass.rawVector.ToString());
    }
}
```
