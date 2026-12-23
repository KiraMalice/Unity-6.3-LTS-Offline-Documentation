---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Analytics.AnalyticsSettings-initializeOnStartup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Analytics.AnalyticsSettings-initializeOnStartup.html"
source_sha256: 5f3f293fecd62d77f4e22735784132f2ae505dfdedc91928fb4b23330e3ea2b9
---

# [AnalyticsSettings](Analytics.AnalyticsSettings.md).initializeOnStartup

## Declaration

```csharp
public static bool initializeOnStartup;
```

### Description

Controls whether Unity initializes Analytics immediately on startup.

Set this property to false to delay the initialization of Analytics until you call [Analytics.ResumeInitialization](Analytics.Analytics.ResumeInitialization.md). For example, if you want to ask the player to opt-in to analytics data collection, set this property to false in an Editor script, ask the player, and then only call `ResumeInitialization` if they approve.  
  
By default `InitializeOnStartup` is true. You can change the value in the Editor using a build script.  
  
Additional resources: [Analytics.Analytics.InitializeOnStartup]], [Analytics.ResumeInitialization](Analytics.Analytics.ResumeInitialization.md)
