---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureMipmapLimitGroups.GetGroups.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureMipmapLimitGroups.GetGroups.html"
source_sha256: 9f9b8c4db5b98618573ce3b6a669307ab816f74fcdcd74281b52e845abfababe
---

# [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md).GetGroups

## Declaration

```csharp
public static string[] GetGroups();
```

### Returns

**string[]**
String array of texture mipmap limit group names.

### Description

Retrieves a string array containing the name of all texture mipmap limit groups available in the project.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Writes the name of all texture mipmap limit groups available in the project to the Unity Console.
    void Start()
    {
        string[] textureMipmapLimitGroupNames = TextureMipmapLimitGroups.GetGroups();

        if (textureMipmapLimitGroupNames.Length == 0)
        {
            Debug.Log("No texture mipmap limit groups have been created in this project.");
        }
        else
        {
            Debug.Log(string.Join(" -- ", textureMipmapLimitGroupNames));
        }
    }
}
```

Additional resources: [RemoveGroup](TextureMipmapLimitGroups.RemoveGroup.md).
