---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Analytics.AnalyticsSettings-testMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Analytics.AnalyticsSettings-testMode.html"
source_sha256: 54af078dffc08c8d31d0de8bf461a188c1945d0fa96ca24f7c704e9a73eeb4b9
---

# [AnalyticsSettings](Analytics.AnalyticsSettings.md).testMode

## Declaration

```csharp
public static bool testMode;
```

### Description

Set to true for testing Analytics integration only within the Editor.

If set to true, `testMode` will cause Analytics events to be flushed immediately by bypassing the local caching (supported only in the Editor).
Use this mode to see Analytics events in the Validator.
