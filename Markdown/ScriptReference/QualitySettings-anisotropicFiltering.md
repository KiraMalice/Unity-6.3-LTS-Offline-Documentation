---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-anisotropicFiltering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-anisotropicFiltering.html"
source_sha256: dc572dfdbaab1fe2e1944864356d73d3ef9d520b8f9c048248092793ba0dde43
---

# [QualitySettings](QualitySettings.md).anisotropicFiltering

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static AnisotropicFiltering anisotropicFiltering;
```

### Description

Global anisotropic filtering mode.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Disable all anisotropic filtering
        QualitySettings.anisotropicFiltering = AnisotropicFiltering.Disable;
    }
}
```

Additional resources: [AnisotropicFiltering](AnisotropicFiltering.md).
