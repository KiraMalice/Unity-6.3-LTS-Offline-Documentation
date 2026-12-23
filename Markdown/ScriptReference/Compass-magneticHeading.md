---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compass-magneticHeading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compass-magneticHeading.html"
source_sha256: 6a5a425e7d6ab354e3b29d0e1bdec3641e66b90f9896bf0e011f0683d8f71730
---

# [Compass](Compass.md).magneticHeading

## Declaration

```csharp
public float magneticHeading;
```

### Description

The heading in degrees relative to the magnetic North Pole. (Read Only)

The value in this property is always measured relative to the top
of the screen in its current orientation.
The heading of magnetic
north is not exactly the same as true geographical north - to get
the exact heading, use the [trueHeading](Compass-trueHeading.md) property.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        // Orient an object to point to magnetic north.
        transform.rotation = Quaternion.Euler(0, -Input.compass.magneticHeading, 0);
    }
}
```
