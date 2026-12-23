---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Belarusian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Belarusian.html"
source_sha256: 1181adb26fd41181d5d2e4a61182440f3b5482e4b88aa76dabc4252c74629b0f
---

# [SystemLanguage](SystemLanguage.md).Belarusian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Belarusian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Belarusian language
        if (Application.systemLanguage == SystemLanguage.Belarusian)
        {
            //Outputs into console that the system is Belarusian
            Debug.Log("This system is in Belarusian. ");
        }
    }
}
```
