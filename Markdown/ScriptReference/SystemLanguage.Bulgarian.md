---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Bulgarian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Bulgarian.html"
source_sha256: b252df4fd7acebe50426a2e396863a1ad27d4b96bbd9a901a6dbeea24fe51739
---

# [SystemLanguage](SystemLanguage.md).Bulgarian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Bulgarian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Bulgarian language
        if (Application.systemLanguage == SystemLanguage.Bulgarian)
        {
            //Outputs into console that the system is Bulgarian
            Debug.Log("This system is in Bulgarian. ");
        }
    }
}
```
