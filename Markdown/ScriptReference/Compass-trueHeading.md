---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compass-trueHeading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compass-trueHeading.html"
source_sha256: 37146571cab1e624b1382ecef904632142729d93f2a04040c0256213d1e975a0
---

# [Compass](Compass.md).trueHeading

## Declaration

```csharp
public float trueHeading;
```

### Description

The heading in degrees relative to the geographic North Pole. (Read Only)

The value in this property is always measured relative to the top
of the screen in its current orientation.
Note, that if you want this property to contain a valid value, you
must also enable location updates by calling
`Input.location.Start()`. (Read Only)  
  
**Note:** On the web platform this property will return the magnetic heading.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Update()
    {
        // Orient an object to point northward.
        transform.rotation = Quaternion.Euler(0, -Input.compass.trueHeading, 0);
    }
}
```
