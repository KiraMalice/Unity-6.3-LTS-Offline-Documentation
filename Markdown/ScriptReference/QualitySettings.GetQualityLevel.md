---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.GetQualityLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.GetQualityLevel.html"
source_sha256: 8dda5941fb7e84f66c708414b9ce78719d9feb03c0ceb4c84b671f0fe3e46783
---

# [QualitySettings](QualitySettings.md).GetQualityLevel

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static int GetQualityLevel();
```

### Returns

**int**
Obtains the current Quality Level.

### Description

Returns the current graphics quality level.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        int qualityLevel = QualitySettings.GetQualityLevel();
    }
}
```

Additional resources: [SetQualityLevel](QualitySettings.SetQualityLevel.md).
