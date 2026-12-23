---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.ProviderSettingsEditor.DisplayBaseSettingsBegin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.ProviderSettingsEditor.DisplayBaseSettingsBegin.html"
source_sha256: 396298ae4cc8e162c6c666b9c65f1c1c78464c89d105f940ccf62849700aec2b
---

# [ProviderSettingsEditor](AdaptivePerformance.Editor.ProviderSettingsEditor.md).DisplayBaseSettingsBegin

## Declaration

```csharp
public bool DisplayBaseSettingsBegin(bool isLegacyAPI);
```

### Returns

**bool**
False if the settings cannot be loaded. Otherwise true.

### Description

Starts the display block of the base settings. Needs to be called if DisplayBaseRuntimeSettings() or DisplayBaseDeveloperSettings() gets called. Needs to be concluded by a call to DisplayBaseSettingsEnd().
Pass isLegacyAPI = false to hide the legacy warning banner and comply with new APIs.
Default is true (for compatibility).
