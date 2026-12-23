---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings-driverCapabilities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings-driverCapabilities.html"
source_sha256: bffe0eab273315613b449e1ca63b5dadc9045eca629a6b84436cc34b37b9e6a8
---

# [AudioSettings](AudioSettings.md).driverCapabilities

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public static AudioSpeakerMode driverCapabilities;
```

### Description

Returns the speaker mode capability of the current audio driver. (Read Only)

```csharp
using UnityEngine;

public class DriverCapabilitiesExample : MonoBehaviour
{
    void Start()
    {
        // Request the highest speaker mode supported by the current audio driver.
        AudioConfiguration config = AudioSettings.GetConfiguration();
        config.speakerMode = AudioSettings.driverCapabilities;
        if (!AudioSettings.Reset(config))
            Debug.LogWarning("Failed to apply speaker mode from driver capabilities.");
    }
}
```
