---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-pixelLightCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-pixelLightCount.html"
source_sha256: cc49befc44f8efa029d53bda18e9c46f06e90d2a53cab9e6ae4992dfd4f813a6
---

# [QualitySettings](QualitySettings.md).pixelLightCount

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static int pixelLightCount;
```

### Description

The maximum number of pixel lights that should affect any object.

If there are more lights illuminating an object, the dimmest ones will be rendered
as vertex lights.  
  
Use this from scripting if you want to have finer control than offered by quality settings
levels.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Use at most one pixel light for every object
        QualitySettings.pixelLightCount = 1;
    }
}
```

Additional resources: [Quality Settings](../Manual/class-QualitySettings.md).
