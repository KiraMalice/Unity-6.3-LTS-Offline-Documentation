---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsProvider-keywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsProvider-keywords.html"
source_sha256: d62845d4e08abfcd0e720df02ad4fc09c450636e5f832bd0362f1791dd8c4ac2
---

# [SettingsProvider](SettingsProvider.md).keywords

## Declaration

```csharp
public IEnumerable<string> keywords;
```

### Description

Gets or sets the list of keywords to compare against what the user is searching for. When the user enters values in the search box on the Settings window, [SettingsProvider.HasSearchInterest](SettingsProvider.HasSearchInterest.md) tries to match those keywords to this list.
