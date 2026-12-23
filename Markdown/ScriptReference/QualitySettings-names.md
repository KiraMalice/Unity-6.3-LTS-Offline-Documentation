---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-names.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-names.html"
source_sha256: 0676fecb1d84bd254ee6854427a2c56f72758b26e9bd4376472da30bde99d5d8
---

# [QualitySettings](QualitySettings.md).names

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static string[] names;
```

### Description

The indexed list of available Quality Settings.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        string[] names;
        names = QualitySettings.names;
    }
}
```
