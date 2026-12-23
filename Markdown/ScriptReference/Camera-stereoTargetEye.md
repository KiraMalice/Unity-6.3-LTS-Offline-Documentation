---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-stereoTargetEye.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-stereoTargetEye.html"
source_sha256: 430cead86ebcde8e2df5805117ac32fa34ad7bae15490612d68f3f404f89c550
---

# [Camera](Camera.md).stereoTargetEye

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public StereoTargetEyeMask stereoTargetEye;
```

### Description

Defines which eye of a VR display the Camera renders into.

This property is only used when Virtual Reality is enabled. The default is to render into both eyes.  
  
The values passed to stereoTargetEye are found in the [StereoTargetEyeMask](StereoTargetEyeMask.md) enum. Every Camera renders to the Main Game Window by default. If you do not want to see the content from this Camera in the Main Game Window, use a Camera with a higher depth value than this Camera, or set the Camera's showDeviceView value to false.  
  
This API is only available with the Built-in renderer.  
  
Additional resources: [StereoTargetEyeMask](StereoTargetEyeMask.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Camera.main.stereoTargetEye = StereoTargetEyeMask.Both;
    }
}
```
