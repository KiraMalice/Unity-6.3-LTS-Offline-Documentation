---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.SetQualityLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.SetQualityLevel.html"
source_sha256: b9862b71260f9f6e337848c89ed6e37bc2302574d2cd4d90572743aa01715bbf
---

# [QualitySettings](QualitySettings.md).SetQualityLevel

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void SetQualityLevel(int index,
bool applyExpensiveChanges = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Quality index to set. |
| applyExpensiveChanges | Should expensive changes be applied (Anti-aliasing etc). |

### Description

Sets a new graphics quality level.

The list of quality levels can be found by going to **Edit** > **Project Settings** > **Quality**. You can add, remove or edit these.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        string[] names = QualitySettings.names;
        GUILayout.BeginVertical();
        for (int i = 0; i < names.Length; i++)
        {
            if (GUILayout.Button(names[i]))
            {
                QualitySettings.SetQualityLevel(i, true);
            }
        }
        GUILayout.EndVertical();
    }
}
```

Note that changing the quality level can be an expensive operation if the new level
has different anti-aliasing setting. It's fine to change the level when applying in-game
quality options, but if you want to dynamically adjust quality level at runtime, pass
false to applyExpensiveChanges so that expensive changes are not always applied.  
  
When building a player quality levels that are not used for that platform are stripped.
You should not expect a given quality setting to be at a given index. It's best to query
the available quality settings and use the returned index.  
  
Additional resources: [GetQualityLevel](QualitySettings.GetQualityLevel.md).
