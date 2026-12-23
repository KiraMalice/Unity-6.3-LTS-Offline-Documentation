---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Swedish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Swedish.html"
source_sha256: f287795f01fbaa49f97cf7225388215d41b8cdf77069e18f71d2976a1559a86b
---

# [SystemLanguage](SystemLanguage.md).Swedish

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Swedish.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Swedish language
        if (Application.systemLanguage == SystemLanguage.Swedish)
        {
            //Outputs into console that the system is Swedish
            Debug.Log("This system is in Swedish. ");
        }
    }
}
```
