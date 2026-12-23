---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanTrait.RequiredBone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanTrait.RequiredBone.html"
source_sha256: 812c94a919916872d7adf64b3e61f65bf1fff33b21de28c8bfafa8fcde1637cb
---

# [HumanTrait](HumanTrait.md).RequiredBone

## Declaration

```csharp
public static bool RequiredBone(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the bone to test. |

### Description

Is the bone a member of the minimal set of bones that Mecanim requires for a human model?

The indexing order of the bones is the same as that used for the [BoneName](HumanTrait.BoneName.md) array.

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
            if (HumanTrait.RequiredBone(i))
                Debug.Log(boneName[i]);
        }
    }
}
```
