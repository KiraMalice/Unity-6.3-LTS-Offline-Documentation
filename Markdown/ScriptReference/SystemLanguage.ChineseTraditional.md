---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.ChineseTraditional.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.ChineseTraditional.html"
source_sha256: 0135de0733732e5d5ae71debdb2dbe386ea1e070fbe08ccfe15df67905350ce1
---

# [SystemLanguage](SystemLanguage.md).ChineseTraditional

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is ChineseTraditional.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Traditional Chinese language
        if (Application.systemLanguage == SystemLanguage.ChineseTraditional)
        {
            //Outputs into console that the system is in Traditional Chinese
            Debug.Log("This system is in Traditional Chinese. ");
        }
    }
}
```
