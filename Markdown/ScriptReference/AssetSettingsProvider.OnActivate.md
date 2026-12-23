---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetSettingsProvider.OnActivate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetSettingsProvider.OnActivate.html"
source_sha256: 14221eb78290ab0d0acb922342fff5c09a66f7ecaa7f61d97228facaaeb36e6d
---

# [AssetSettingsProvider](AssetSettingsProvider.md).OnActivate

## Declaration

```csharp
public void OnActivate(string searchContext,
UIElements.VisualElement rootElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| searchContext | Search context in the search box on the Settings window. |
| rootElement | Root of the UIElements tree. If you add to this root, the SettingsProvider uses UIElements instead of calling [SettingsProvider.OnGUI](SettingsProvider.OnGUI.md) to build the UI. If you do not add to this VisualElement, then you must use the IMGUI to build the UI. |

### Description

Overrides [SettingsProvider.OnActivate](SettingsProvider.OnActivate.md) for this AssetSettingsProvider.
