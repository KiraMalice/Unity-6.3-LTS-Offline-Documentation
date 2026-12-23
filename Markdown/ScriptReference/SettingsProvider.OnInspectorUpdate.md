---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsProvider.OnInspectorUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsProvider.OnInspectorUpdate.html"
source_sha256: 5ef0c97a8f5fa57d280552726f883a141f96e5c6be3ad67498724aee8602c242
---

# [SettingsProvider](SettingsProvider.md).OnInspectorUpdate

## Declaration

```csharp
public void OnInspectorUpdate();
```

### Description

OnInspectorUpdate is called at 10 frames per second to give the inspector a chance to update. See [EditorWindow.OnInspectorUpdate](EditorWindow.OnInspectorUpdate.md) for more details.

```csharp
using UnityEditor;
public static class PresetManagerHelper
{
    [SettingsProvider]
    static SettingsProvider CreatePresetManagerProvider()
    {
        var provider = AssetSettingsProvider.CreateProviderFromAssetPath(
            "Project/Preset Manager", "ProjectSettings/PresetManager.asset");
        provider.inspectorUpdateHandler += () =>
        {
            // When PresetManager is updated from the inspector, check to see if we need to update the Preset Settings View.
            if (provider.settingsEditor != null &&
                provider.settingsEditor.serializedObject.UpdateIfRequiredOrScript())
            {
                provider.Repaint();
            }
        };
        return provider;
    }
}
```
