---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Basque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Basque.html"
source_sha256: f38654097a7b490a0ab374482dde03170b12a202ddfd0708dfa3eecc57453cab
---

# [SystemLanguage](SystemLanguage.md).Basque

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Basque.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Basque language
        if (Application.systemLanguage == SystemLanguage.Basque)
        {
            //Outputs into console that the system is Basque
            Debug.Log("This system is in Basque. ");
        }
    }
}
```
