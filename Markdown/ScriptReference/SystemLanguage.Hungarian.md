---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Hungarian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Hungarian.html"
source_sha256: 60d576967ae80b0789ca4213d41bf7723b638d9ef82f50311c02c23c61eb38a9
---

# [SystemLanguage](SystemLanguage.md).Hungarian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Hungarian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Hungarian language
        if (Application.systemLanguage == SystemLanguage.Hungarian)
        {
            //Outputs into console that the system is Hungarian
            Debug.Log("This system is in Hungarian. ");
        }
    }
}
```
