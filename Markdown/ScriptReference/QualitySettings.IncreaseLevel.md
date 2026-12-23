---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.IncreaseLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.IncreaseLevel.html"
source_sha256: 658e60ae68f572a0800cfef1b354b46bab5c3b03362609a47c2db4ddc8b17c7c
---

# [QualitySettings](QualitySettings.md).IncreaseLevel

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void IncreaseLevel(bool applyExpensiveChanges = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| applyExpensiveChanges | Should expensive changes be applied (Anti-aliasing etc). |

### Description

Increase the current quality level.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        QualitySettings.IncreaseLevel(false);
    }
}
```

[IncreaseLevel](QualitySettings.IncreaseLevel.md) and [DecreaseLevel](QualitySettings.DecreaseLevel.md) functions only apply anti-aliasing if applyExpensiveChanges is true.  
  
Additional resources: [DecreaseLevel](QualitySettings.DecreaseLevel.md), [Quality Settings](../Manual/class-QualitySettings.md).
