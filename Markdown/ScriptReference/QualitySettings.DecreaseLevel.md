---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.DecreaseLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.DecreaseLevel.html"
source_sha256: 1199299be51ea3d64eddcffb3db0ab235e076b9535f5a956b764203929162fd6
---

# [QualitySettings](QualitySettings.md).DecreaseLevel

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void DecreaseLevel(bool applyExpensiveChanges = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| applyExpensiveChanges | Should expensive changes be applied (Anti-aliasing etc). |

### Description

Decrease the current quality level.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        QualitySettings.DecreaseLevel(false);
    }
}
```

[IncreaseLevel](QualitySettings.IncreaseLevel.md) and [DecreaseLevel](QualitySettings.DecreaseLevel.md) functions only apply anti-aliasing if applyExpensiveChanges is true.  
  
Additional resources: [IncreaseLevel](QualitySettings.IncreaseLevel.md), [Quality Settings](../Manual/class-QualitySettings.md).
