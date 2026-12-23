---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.ProviderSettingsEditor.DisplayBaseSettingsEnd.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.ProviderSettingsEditor.DisplayBaseSettingsEnd.html"
source_sha256: 0787cfbefd2402074589d92c11ce32a38e2dc5f70691eb559da1027899bca873
---

# [ProviderSettingsEditor](AdaptivePerformance.Editor.ProviderSettingsEditor.md).DisplayBaseSettingsEnd

## Declaration

```csharp
public void DisplayBaseSettingsEnd(bool isLegacyAPI);
```

### Description

Ends the display block of the base settings. Needs to be called if DisplayBaseSettingsBegin() is called.
Pass isLegacyAPI = false to comply with new APIs in this class.
Default is true (for compatibility).
