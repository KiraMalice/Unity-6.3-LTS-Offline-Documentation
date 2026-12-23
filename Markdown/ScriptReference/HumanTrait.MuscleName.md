---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.MuscleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.MuscleName.html"
source_sha256: 61311e25b4a3be7482e67ce902356f02902c6fba4da947856637f55044fb381b
---

# [HumanTrait](HumanTrait.md).MuscleName

## Declaration

```csharp
public static string[] MuscleName;
```

### Description

Array of the names of all human muscle types defined by Mecanim.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        string[] muscleName = HumanTrait.MuscleName;
        for (int i = 0; i < HumanTrait.BoneCount; ++i)
        {
            Debug.Log(muscleName[i]);
        }
    }
}
```
