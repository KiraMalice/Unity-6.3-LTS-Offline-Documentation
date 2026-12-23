---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compass-timestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compass-timestamp.html"
source_sha256: e2ac1fed25d239f5053360535b5ce579a12ac369634711cb7d6b2738b5522205
---

# [Compass](Compass.md).timestamp

## Declaration

```csharp
public double timestamp;
```

### Description

Indicates the time elapsed since the compass heading was last updated. (Read Only)

**Android**: The time elapsed is represented in seconds since the device was last turned on.  
  
**iOS**: The time elapsed is represented in seconds since the Unix epoch January 1, 1970.

```csharp
using UnityEngine;

public class CompassTimeStamp : MonoBehaviour
{
    private double previousTimeStamp = 0;

    private void Start()
    {
        Input.location.Start();
        Input.compass.enabled = true;
        Debug.Log($"compass.enabled: {Input.compass.enabled}");
        RecordPreviousTimeStamp();
    }
    void Update()
    {
        Debug.Log($"frame delta: {Time.deltaTime} compass timestamp: {Input.compass.timestamp} compass delta: {Input.compass.timestamp - previousTimeStamp}");
        RecordPreviousTimeStamp();
    }

    private void RecordPreviousTimeStamp()
    {
        previousTimeStamp = Input.compass.timestamp;
    }
}
```
