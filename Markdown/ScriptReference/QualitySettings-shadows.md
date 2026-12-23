---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-shadows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-shadows.html"
source_sha256: 8b7da8f17e8fc5e24a476aa5b68ecbcb14baa21af9d0bea5a3bc05b9a7ef9c2e
---

# [QualitySettings](QualitySettings.md).shadows

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static ShadowQuality shadows;
```

### Description

Real-time Shadows type to be used.

This determines which type of shadows should be used. The available options are Hard and Soft Shadows, Hard Shadows Only and Disable Shadows.  
  
Additional resources: [Light.shadows](Light-shadows.md).

```csharp
using UnityEngine;

// Let the shadow quality be selected

public class ExampleScript : MonoBehaviour
{
    private int selection = 0;
    private string[] itemName = {"   Disable   ", "   HardOnly   ", "   Hard and Soft   "};

    void Start()
    {
        QualitySettings.shadows = ShadowQuality.All;
    }

    void OnGUI()
    {
        GUILayout.BeginVertical("Box");
        selection = GUILayout.SelectionGrid(selection, itemName, 1, GUILayout.MinWidth(200), GUILayout.MinHeight(100));
        GUILayout.EndVertical();

        switch (selection)
        {
            case 0: QualitySettings.shadows = ShadowQuality.Disable; break;
            case 1: QualitySettings.shadows = ShadowQuality.HardOnly; break;
            default: QualitySettings.shadows = ShadowQuality.All; break;
        }
    }
}
```
