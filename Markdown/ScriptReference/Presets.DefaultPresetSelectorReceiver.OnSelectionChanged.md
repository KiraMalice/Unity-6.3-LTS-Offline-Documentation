---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.DefaultPresetSelectorReceiver.OnSelectionChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.DefaultPresetSelectorReceiver.OnSelectionChanged.html"
source_sha256: aa21cebb3f9b7bbfd7420feffbb2b1d4c00dc828d7ce04059cee2b72a2a89f8c
---

**Method group is Obsolete**

# [DefaultPresetSelectorReceiver](Presets.DefaultPresetSelectorReceiver.md).OnSelectionChanged

## Declaration

```csharp
Obsolete 


public void OnSelectionChanged(Presets.Preset selection);
```

### Description

Applies the [Preset](Presets.Preset.md) to each target. If [Preset](Presets.Preset.md) is null, this method reverts the value of each target.

```csharp
using UnityEditor;
using UnityEditor.Presets;
using UnityEngine;

public class DefaultPresetSelectorReceiver : PresetSelectorReceiver
{
    Object[] m_Targets;
    Preset[] m_InitialValues;

    public override void OnSelectionChanged(Preset selection)
    {
        if (selection != null)
        {
            foreach (var target in m_Targets)
            {
                selection.ApplyTo(target);
            }
        }
        else
        {
            for (int i = 0; i < m_Targets.Length; i++)
            {
                m_InitialValues[i].ApplyTo(m_Targets[i]);
            }
        }
    }
}
```
