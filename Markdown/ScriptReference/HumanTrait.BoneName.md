---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.BoneName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.BoneName.html"
source_sha256: 2e04ecafc2985c0dfd68e1cc08d4fb616567ba31cf2e94e630b19c54ac74ec65
---

# [HumanTrait](HumanTrait.md).BoneName

## Declaration

```csharp
public static string[] BoneName;
```

### Description

Array of the names of all human bone types defined by Mecanim.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        string[] boneName = HumanTrait.BoneName;
        for (int i = 0; i < HumanTrait.BoneCount; ++i)
        {
            Debug.Log(boneName[i]);
        }
    }
}
```
