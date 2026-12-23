---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-resolutionScalingFixedDPIFactor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-resolutionScalingFixedDPIFactor.html"
source_sha256: 9e565d2f328eca62a95f3b82c858b9537987f38e8aeb3b2e96d54c71c78543de
---

# [QualitySettings](QualitySettings.md).resolutionScalingFixedDPIFactor

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static float resolutionScalingFixedDPIFactor;
```

### Description

In resolution scaling mode, this factor is used to multiply with the target Fixed DPI specified to get the actual Fixed DPI to use for this quality setting.

Additional resources: [Multi-Resolution UI](../Manual/HOWTO-UIMultiResolution.md), [Quality Settings](../Manual/class-QualitySettings.md).

```csharp
using UnityEngine;

public class StartupExampleScript : MonoBehaviour
{
    void Start()
    {
        // Set the target Fixed DPI for this quality setting to be half of the default.
        QualitySettings.resolutionScalingFixedDPIFactor = 0.5f;
    }
}
```

Additional resources: [Quality Settings](../Manual/class-QualitySettings.md).
