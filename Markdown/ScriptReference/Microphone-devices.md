---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Microphone-devices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Microphone-devices.html"
source_sha256: 9187cc4b357cfe19eae561087be57427be039e182ab3932b7d67ed5103e3a31b
---

# [Microphone](Microphone.md).devices

[Switch to Manual](../Manual/class-Microphone.md "Go to Microphone Component in the Manual")

## Declaration

```csharp
public static string[] devices;
```

### Description

A list of available microphone devices, identified by name.

You can use the name with the [Start](Microphone.Start.md) and [End](Microphone.End.md) functions to specify which microphone you wish to start/stop recording.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Get list of Microphone devices and print the names to the log
    void Start()
    {
        foreach (var device in Microphone.devices)
        {
            Debug.Log("Name: " + device);
        }
    }
}
```

Additional resources: [Start](Microphone.Start.md), [End](Microphone.End.md), [IsRecording](Microphone.IsRecording.md).
