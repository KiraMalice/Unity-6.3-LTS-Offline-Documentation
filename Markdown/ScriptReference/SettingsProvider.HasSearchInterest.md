---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsProvider.HasSearchInterest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsProvider.HasSearchInterest.html"
source_sha256: 0b99ec23cb8d34cfbe4bda91760c23f1f254e597448acc534d7707cba1b842c4
---

# [SettingsProvider](SettingsProvider.md).HasSearchInterest

## Declaration

```csharp
public bool HasSearchInterest(string searchContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| searchContext | Search terms that the user entered in the search box on the Settings window. |

### Returns

**bool**
True if the SettingsProvider matched the search term and if it should appear.

### Description

Checks whether the SettingsProvider should appear when the user types something in the Settings window search box. SettingsProvider tries to match the search terms (even partially) to any of the [SettingsProvider.keywords](SettingsProvider-keywords.md). The search is case insensitive.
