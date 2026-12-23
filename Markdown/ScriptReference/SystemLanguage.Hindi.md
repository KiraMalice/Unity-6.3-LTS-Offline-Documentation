---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Hindi.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Hindi.html"
source_sha256: a73b8ec36b2b8d22d574998df5480620e3d4812ada4becd6a71a5d750467b07d
---

# [SystemLanguage](SystemLanguage.md).Hindi

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Hindi.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Hindi language
        if (Application.systemLanguage == SystemLanguage.Hindi)
        {
            //Outputs into console that the system is Hindi
            Debug.Log("This system is in Hindi. ");
        }
    }
}
```
