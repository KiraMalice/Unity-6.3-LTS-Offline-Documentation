---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.DefaultPresetSelectorReceiver.OnSelectionClosed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.DefaultPresetSelectorReceiver.OnSelectionClosed.html"
source_sha256: 0109ca2ff4c7f3099a9daec8d8fa258ec401344024a8fff3441ff3042c8fd5fe
---

**Method group is Obsolete**

# [DefaultPresetSelectorReceiver](Presets.DefaultPresetSelectorReceiver.md).OnSelectionClosed

## Declaration

```csharp
Obsolete 


public void OnSelectionClosed(Presets.Preset selection);
```

### Description

Applies the current selection and then destroys itself.

```csharp
using UnityEditor;
using UnityEditor.Presets;
using UnityEngine;

public class DefaultPresetSelectorReceiver : PresetSelectorReceiver
{
    Object[] m_Targets;
    Preset[] m_InitialValues;

    public override void OnSelectionClosed(Preset selection)
    {
        OnSelectionChanged(selection);
        DestroyImmediate(this);
    }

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
