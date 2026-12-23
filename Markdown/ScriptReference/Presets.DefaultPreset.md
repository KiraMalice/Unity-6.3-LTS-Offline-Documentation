---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.DefaultPreset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.DefaultPreset.html"
source_sha256: 242ff86825a5f34aff1d2d54b97e34a3c079098c950317befe061e3ba0a8f364
---

# DefaultPreset

struct in
UnityEditor.Presets

## Declaration

```csharp

```

### Description

This structure defines a default Preset.
See Preset.GetDefaultListForType and Preset.SetDefaultListForType for usage.

### Properties

| Property | Description |
| --- | --- |
| [enabled](Presets.DefaultPreset-enabled.md) | Set this value to false to disable this DefaultPreset setting from the default preset list without removing it. |
| [filter](Presets.DefaultPreset-filter.md) | The search filter that is compared against the object instance. The DefaultPreset.m\_Preset is applied to the object instance if it matches the search filter. |
| [preset](Presets.DefaultPreset-preset.md) | The Preset applied to an object instance when it matches the search filter defined by DefaultPreset.m\_Filter. |
