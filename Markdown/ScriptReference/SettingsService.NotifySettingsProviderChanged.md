---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsService.NotifySettingsProviderChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsService.NotifySettingsProviderChanged.html"
source_sha256: 65869ac311604dec960175989bcc2f6fa65fa32a1e719c2ea9bbbf062eb6cffa
---

# [SettingsService](SettingsService.md).NotifySettingsProviderChanged

## Declaration

```csharp
public static void NotifySettingsProviderChanged();
```

### Description

Use this function to notify the SettingsService that a SettingsProvider changed.

The client managing the SettingsProvider should call this function when a SettingsProvider is added, removed, or modified and the Settings window needs to be refreshed.

```csharp
using System.Linq;
using UnityEditor;

class MyCustomSettingsProcessor : AssetPostprocessor
{
    const string k_MyCustomSettingsPath = "Resources/MyCustomSettings.asset";
    static void OnPostprocessAllAssets(string[] importedAssets, string[] deletedAssets, string[] movedAssets, string[] movedFromAssetPaths)
    {
        var settingsTouched = importedAssets.Any(a => a.Contains(k_MyCustomSettingsPath));
        settingsTouched = settingsTouched || deletedAssets.Any(a => a.Contains(k_MyCustomSettingsPath));
        settingsTouched = settingsTouched || movedAssets.Any(a => a.Contains(k_MyCustomSettingsPath));
        settingsTouched = settingsTouched || movedFromAssetPaths.Any(a => a.Contains(k_MyCustomSettingsPath));

        if (settingsTouched)
        {
            // Notify the SettingsWindow that MyCustomSettings has been removed or added. This tells the SettingsWindow to Add/Remove
            // a new Settings section.
            SettingsService.NotifySettingsProviderChanged();
        }
    }
}
```
